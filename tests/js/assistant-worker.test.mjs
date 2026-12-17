// Tests of the family-assistant Worker's HTTP handler with a mocked knowledge base, Gemini
// and Cache API: the Origin guard, input validation, the optional rate limiter, viewer
// personalisation by unguessable token only (never by a name, never cached, never echoed),
// relational-question detection and the prompt's kinship wording.
import { afterEach, beforeEach, test } from "node:test";
import assert from "node:assert/strict";

import worker, { isRelationalQuestion, resolveSources, resolveViewer } from "../../workers/family-assistant/worker.js";

const SITE = "https://juanarmond.github.io";
const KB_BASE = "https://kb.example/kb/";
const TOKEN = "k3J9xQ2mV7pL0aZ5tR8wY1bN4cD6eF"; // 30 chars of base64url
const realFetch = globalThis.fetch;
const realCaches = globalThis.caches;

const KB = {
  generated: "2026-12-01T00:00:00Z",
  people: {
    "P-0100": { name: "Ana Velha", source_ids: [] },
    "P-0101": { name: "Bento Velho", source_ids: [] },
  },
  families: { "F-0100": { partners: ["P-0100"], children: ["P-0101"] } },
  sources: {},
};
const NAME_INDEX = { generated: KB.generated, names: { "ana velha": ["P-0100"], "bento velho": ["P-0101"] }, tokens: {} };
const REGISTRY = JSON.stringify({
  _comment: { token: TOKEN.replace(/./g, "z") },
  ana: { name: "Ana", full_name: "Ana Example", born: "2000", relation_en: "a test viewer", parents_en: "child of X and Y", lineage: "Test lineage" },
  bia: { token: "short", name: "Bia", full_name: "Bia Example" },
  cris: { token: TOKEN, name: "Cris", full_name: "Cris Example", born: "1990", relation_en: "a test viewer", parents_en: "child of X and Y", lineage: "Test lineage" },
});

let gemini;   // the request bodies Gemini received
let cacheMap; // the in-memory Cache API
let pending;  // ctx.waitUntil promises
let kbFetches; // downloads of knowledge-base.json

beforeEach(() => {
  gemini = [];
  cacheMap = new Map();
  pending = [];
  kbFetches = 0;
  globalThis.caches = {
    default: {
      async match(request) {
        const hit = cacheMap.get(request.url);
        return hit ? new Response(hit) : undefined;
      },
      async put(request, response) { cacheMap.set(request.url, await response.text()); },
    },
  };
  globalThis.fetch = async (url, init = {}) => {
    const href = String(url);
    if (href.startsWith("https://generativelanguage.googleapis.com/")) {
      gemini.push(JSON.parse(init.body));
      return Response.json({ candidates: [{ content: { parts: [{ text: `answer ${gemini.length}` }] } }] });
    }
    if (href === `${KB_BASE}knowledge-base.json`) {
      kbFetches += 1;
      return Response.json(KB);
    }
    if (href === `${KB_BASE}name-index.json`) return Response.json(NAME_INDEX);
    if (href.startsWith(KB_BASE)) return new Response("not found", { status: 404 });
    throw new Error(`unexpected fetch ${href}`);
  };
});
afterEach(() => {
  globalThis.fetch = realFetch;
  globalThis.caches = realCaches;
});

function env(extra = {}) {
  return { GEMINI_API_KEY: "test-key", KB_BASE, ...extra };
}

function ask(body, { origin = SITE, path = "/", raw = false } = {}) {
  const headers = { "Content-Type": "application/json" };
  if (origin) headers.Origin = origin;
  return new Request(`https://family-assistant.example${path}`, {
    method: "POST",
    headers,
    body: raw ? body : JSON.stringify(body),
  });
}

async function call(request, environment = env()) {
  const response = await worker.fetch(request, environment, { waitUntil: (promise) => pending.push(promise) });
  await Promise.all(pending);
  return response;
}

test("requests without the site's Origin are refused before any Gemini call", async () => {
  for (const origin of [null, "https://evil.example"]) {
    const response = await call(ask({ question: "Who was Ana Velha?" }, { origin }));
    assert.equal(response.status, 403);
    assert.equal(response.headers.get("Access-Control-Allow-Origin"), SITE);
  }
  const suggest = await call(ask({ lang: "en" }, { origin: null, path: "/suggest" }));
  assert.equal(suggest.status, 403);
  assert.equal(gemini.length, 0);
  const local = await call(ask({ question: "Who was Ana Velha?" }, { origin: "http://localhost:8765" }));
  assert.equal(local.status, 200);
  assert.equal(local.headers.get("Access-Control-Allow-Origin"), "http://localhost:8765");
});

test("malformed or oversized input is a 400/413 with CORS headers, never a 500", async () => {
  const cases = [
    [ask("null", { raw: true }), 400],
    [ask("[1, 2]", { raw: true }), 400],
    [ask("{not json", { raw: true }), 400],
    [ask({ question: 42 }), 400],
    [ask({ question: ["Who was Ana Velha?"] }), 400],
    [ask({ question: "   " }), 400],
    [ask({ question: "x".repeat(2001) }), 413],
    [ask({ question: "Who?", padding: "x".repeat(9000) }), 413],
  ];
  for (const [request, status] of cases) {
    const response = await call(request);
    assert.equal(response.status, status);
    assert.equal(response.headers.get("Access-Control-Allow-Origin"), SITE);
    assert.equal(typeof (await response.json()).error, "string");
  }
  assert.equal(gemini.length, 0);
});

test("the optional rate limiter blocks Gemini calls, serves cached answers, and fails open", async () => {
  const keys = [];
  const blocked = { RATE_LIMITER: { async limit({ key }) { keys.push(key); return { success: false }; } } };
  const limited = await call(ask({ question: "Who was Ana Velha?" }), env(blocked));
  assert.equal(limited.status, 429);
  assert.equal(limited.headers.get("Access-Control-Allow-Origin"), SITE);
  assert.equal(gemini.length, 0);
  assert.deepEqual(keys, ["unknown"]);

  const first = await call(ask({ question: "Who was Ana Velha?" }));
  assert.equal(first.headers.get("X-Cache"), "MISS");
  const fetchesBefore = kbFetches;
  const cached = await call(ask({ question: "Who was Ana Velha?" }), env(blocked));
  assert.equal(cached.status, 200);
  assert.equal(cached.headers.get("X-Cache"), "HIT");
  assert.equal(kbFetches, fetchesBefore, "a cached answer never downloads the knowledge base");

  const broken = { RATE_LIMITER: { async limit() { throw new Error("binding down"); } } };
  const open = await call(ask({ question: "Who was Bento Velho?" }), env(broken));
  assert.equal(open.status, 200);
});

test("a name in the question never unlocks the viewer registry or reveals who is in it", async () => {
  const environment = env({ VIEWER_REGISTRY: REGISTRY });
  for (const question of ["I am Cris", "Eu sou Ana", "My name is Cris Example"]) {
    const response = await call(ask({ question }), environment);
    const body = await response.json();
    assert.deepEqual(Object.keys(body), ["answer"]);
    assert.doesNotMatch(gemini.at(-1).system_instruction.parts[0].text, /^VIEWER CONTEXT/);
  }
  // A label, a token-less entry's name, a weak token, or a near-miss never match either.
  for (const viewer of ["cris", "ana", "short", TOKEN.slice(0, -1), TOKEN.toLowerCase(), 123]) {
    const response = await call(ask({ question: "Who was Ana Velha?", viewer }), environment);
    assert.notEqual(response.headers.get("X-Cache"), "BYPASS");
    assert.doesNotMatch(gemini.at(-1).system_instruction.parts[0].text, /^VIEWER CONTEXT/);
  }
});

test("the right token personalises the answer, which is never cached or served to others", async () => {
  const environment = env({ VIEWER_REGISTRY: REGISTRY });
  const personal = await call(ask({ question: "Where do I come from?", viewer: TOKEN }), environment);
  assert.equal(personal.headers.get("X-Cache"), "BYPASS");
  assert.deepEqual(Object.keys(await personal.json()), ["answer"]);
  const prompt = gemini.at(-1).system_instruction.parts[0].text;
  assert.match(prompt, /^VIEWER CONTEXT — The person reading this answer is Cris Example \(born 1990\)/);
  assert.equal(cacheMap.size, 0, "a personalised answer must not reach the shared cache");

  // The same question anonymously goes to Gemini without the personal context, and is cached.
  const anonymous = await call(ask({ question: "Where do I come from?" }), environment);
  assert.equal(anonymous.headers.get("X-Cache"), "MISS");
  assert.doesNotMatch(gemini.at(-1).system_instruction.parts[0].text, /^VIEWER CONTEXT/);
  assert.equal(cacheMap.size, 1);
  assert.ok(![...cacheMap.keys()].some((key) => key.includes("viewer")));

  // ...and a personalised request never reads that shared answer either.
  const callsBefore = gemini.length;
  const again = await call(ask({ question: "Where do I come from?", viewer: TOKEN }), environment);
  assert.equal(again.headers.get("X-Cache"), "BYPASS");
  assert.equal(gemini.length, callsBefore + 1);
});

test("resolveSources keeps only the document IDs the knowledge base holds", () => {
  const kb = { sources: { "PAR-0076": {}, "CIV-0001": {} } };
  assert.deepEqual(resolveSources("Per PAR-0076, CIV-0001 and PAR-0076 again", kb), ["PAR-0076", "CIV-0001"]);
  assert.deepEqual(resolveSources("What about ABC-1234, XPAR-0076 or PAR-00761?", kb), []);
});

test("resolveViewer matches only a strong per-entry token", () => {
  assert.equal(resolveViewer(REGISTRY, TOKEN).full_name, "Cris Example");
  assert.equal(resolveViewer(REGISTRY, "short"), null);
  assert.equal(resolveViewer(REGISTRY, TOKEN.replace(/./g, "z")), null, "_-prefixed keys are ignored");
  assert.equal(resolveViewer("{not json", TOKEN), null);
  assert.equal(resolveViewer(undefined, TOKEN), null);
  assert.equal(resolveViewer(REGISTRY, `${TOKEN}${"x".repeat(200)}`), null);
});

test("relational questions are detected in their inflected forms", () => {
  for (const question of [
    "How is Ana Velha related to Bento Velho?",
    "Are Ana and Bento relatives?",
    "Who are the ancestors shared by Ana and Bento?",
    "Is Bento a descendant of Ana?",
    "Como Ana está ligada a Bento?",
    "Como Ana está ligado a Bento?",
    "Qual o parentesco entre Ana e Bento?",
    "Bento é descendente de Ana?",
    "Ana está relacionada com Bento?",
    "Qual a RELAÇÃO entre Ana e Bento?",
    "Qual a conexao entre Ana e Bento?",
  ]) {
    assert.ok(isRelationalQuestion(question), question);
  }
  for (const question of ["Who was Ana Velha?", "Quem foram os pais de Bento?", "Tell me about Ana's parents"]) {
    assert.ok(!isRelationalQuestion(question), question);
  }
});

test("the knowledge base reaches Gemini as served, without re-serialising", async () => {
  await call(ask({ question: "Who was Ana Velha?" }));
  assert.ok(gemini.at(-1).contents[0].parts[0].text.includes(`\n${JSON.stringify(KB)}\n`));
});

test("the prompt hard-codes no kinship to a named ancestor", async () => {
  await call(ask({ question: "Who was Ana Velha?" }));
  const prompt = gemini.at(-1).system_instruction.parts[0].text;
  assert.doesNotMatch(prompt, /Celina|great-grandmother|line down to \*\*Iris/);
  assert.doesNotMatch(prompt, /bridge down to Iris/);
});
