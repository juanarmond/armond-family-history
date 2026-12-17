// Parity checks for code that must stay identical across separately deployed files. Each
// Worker is a single self-contained file (pasted into the Cloudflare dashboard) and sw.js is a
// classic service worker, so they cannot import shared modules: these tests keep the copies
// in step instead.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

import * as assistant from "../../workers/family-assistant/worker.js";
import * as notify from "../../workers/family-notify/worker.js";
import * as counter from "../../workers/visitor-counter/worker.js";
import { BRANCHES } from "../../family-tree-viewer/branches.js";

const viewerFile = (name) => readFile(new URL(`../../family-tree-viewer/${name}`, import.meta.url), "utf8");

test("every Worker allows the same site origin", () => {
  assert.equal(notify.ALLOW_ORIGIN, assistant.ALLOW_ORIGIN);
  assert.equal(counter.ALLOW_ORIGIN, assistant.ALLOW_ORIGIN);
});

test("isAllowedOrigin behaves identically in family-assistant and family-notify", () => {
  const origins = [
    assistant.ALLOW_ORIGIN, `${assistant.ALLOW_ORIGIN}/`, "http://localhost", "http://localhost:8765",
    "https://127.0.0.1:3000", "http://localhost.evil.example", "https://juanarmond.github.io.evil.example",
    "https://evil.example", "null", "",
  ];
  for (const origin of origins) {
    assert.equal(notify.isAllowedOrigin(origin), assistant.isAllowedOrigin(origin), origin);
  }
});

test("sameSecret behaves identically in family-assistant and family-notify", () => {
  const pairs = [
    ["token", "token"], ["token", "tokem"], ["token", "token-longer"], ["token-longer", "token"],
    ["", ""], [undefined, "token"], ["token", undefined], [null, null], ["ção", "ção"], ["ção", "cao"],
  ];
  for (const [given, expected] of pairs) {
    assert.equal(notify.sameSecret(given, expected), assistant.sameSecret(given, expected), `${given} / ${expected}`);
  }
});

test("the service worker posts to the same notify Worker as the app", async () => {
  const notifyApi = (source) => /const NOTIFY_API = "([^"]+)";/.exec(source)?.[1];
  const [app, sw] = await Promise.all([viewerFile("app.js"), viewerFile("sw.js")]);
  assert.ok(notifyApi(app), "NOTIFY_API not found in app.js");
  assert.equal(notifyApi(sw), notifyApi(app));
});

test("the assistant prompt names the viewer's four branches and their root ancestors", () => {
  const prompt = assistant.SYSTEM_PROMPT.replace(/\s+/g, " ");
  const labels = BRANCHES.map((branch) => branch.label);
  assert.ok(prompt.includes(`(the ${labels.slice(0, -1).join(", ")} and ${labels.at(-1)} lines)`), labels.join(", "));
  const rootIds = BRANCHES.map((branch) => branch.rootId);
  assert.ok(prompt.includes(`(${rootIds.join(", ")})`), rootIds.join(", "));
});
