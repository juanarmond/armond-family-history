// Family branches — "the four rivers". The subject's four grandparents each head a branch:
// their own ancestors plus the deceased children of every couple in that line (siblings of
// an ancestor, aunts and uncles). A viewer can follow one branch, several, or everything,
// and the app scopes search, the home screen, What's new and the Family Story to that
// choice. Pure functions over the projected tree data (no DOM), so they are unit-tested
// under Node (tests/js/branches.test.mjs).

export const SUBJECT_ID = "P-0001";

// The four branches, in the order the Family Story tells them (`river`). Each `rootId` is a
// grandparent of the subject; which parent's side it is on is derived from the tree. `side`
// names that parent as the subject's father's or mother's side — the one kinship fact the tree
// cannot give on the public site, which withholds the living parents' sex (the Family Story
// tells it openly). The colours are kept clear of the evidence-tier colours (confirmed /
// strong / hypothesis).
export const BRANCHES = [
  { key: "armond", rootId: "P-0004", label: "Armond", colour: "#2f5d43", river: 1, side: "paternal" },
  { key: "engracio", rootId: "P-0005", label: "Engracio", colour: "#6f458c", river: 2, side: "paternal" },
  { key: "muniz", rootId: "P-0006", label: "Muniz", colour: "#3d6b8c", river: 3, side: "maternal" },
  { key: "bohrer", rootId: "P-0007", label: "Bohrer", colour: "#8c4a5a", river: 4, side: "maternal" },
];

// The publication rule, fail-closed (as scripts/validation/model.py is_living): anyone not
// recorded as deceased is treated as living. Works on raw and projected people alike.
export const isLiving = (person) => person?.privacy !== "deceased";

// A relationship the viewer draws: every status except "rejected" (the one rule for which
// parent, partner or marriage links are shown).
export const isVisibleRelationship = (relationship) => relationship?.status !== "rejected";

// How many people the archive shows by name: a public people count never includes the living
// (fail-closed: anyone not recorded as deceased is left out).
export const publicPeopleCount = (people) => Object.values(people || {}).filter((person) => !isLiving(person)).length;

// A person's parents on every link that is not rejected (each parent once).
export const visibleParents = (parentsByChild, personId) => [...new Set(
  (parentsByChild[personId] || [])
    .filter(isVisibleRelationship)
    .map((relationship) => relationship.parentId),
)];

// The branches whose grandparent is a visible parent of `parentId`: for the subject's father or
// mother, the branches on that side.
export const branchesThroughParent = (parentsByChild, parentId, config = BRANCHES) => {
  const parents = visibleParents(parentsByChild, parentId);
  return config.filter((branch) => parents.includes(branch.rootId));
};

// The year a structured date can honestly show, read only from its structured fields — never
// from its free text, which may quote a rejected lead or another record's date ("the secondary
// 'b.1806' is rejected as a lead"). Returns { year, qualifier }: qualifier null for an exact,
// month or year date; "about" for an approximate, inferred or range date (the middle of its
// earliest–latest bounds, or the one bound it has); "before" (its latest bound) or "after" (its
// earliest bound). An unknown or conflicting date has no year: null.
export function dateYear(date) {
  if (!date || typeof date !== "object") return null;
  const bound = (value) => (Number.isInteger(value) && value > 0 ? value : null);
  switch (date.kind) {
    case "exact": {
      const year = bound(typeof date.value === "string" ? Number(date.value.slice(0, 4)) : null);
      return year ? { year, qualifier: null } : null;
    }
    case "month":
    case "year":
      return bound(date.year) ? { year: date.year, qualifier: null } : null;
    case "before":
      return bound(date.latest) ? { year: date.latest, qualifier: "before" } : null;
    case "after":
      return bound(date.earliest) ? { year: date.earliest, qualifier: "after" } : null;
    case "approximate":
    case "inferred":
    case "range": {
      const earliest = bound(date.earliest);
      const latest = bound(date.latest);
      const year = earliest && latest ? Math.round((earliest + latest) / 2) : earliest || latest;
      return year ? { year, qualifier: "about" } : null;
    }
    default:
      return null; // unknown, conflicting, or a shape this viewer does not know
  }
}

// The earliest year a structured date allows: an exact, month or year date's own year, the lower
// bound of an approximate one, the bound a "before"/"after" date has. Never read from free text.
export function yearOfDate(date) {
  const shown = dateYear(date);
  if (!shown) return null;
  return shown.qualifier === "about" && Number.isInteger(date.earliest) && date.earliest > 0 ? date.earliest : shown.year;
}

// The earliest year an original record documents a person: one of their own events that is
// confirmed or strong evidence and rests on at least one record the validator would let confirm
// a conclusion — an original or a faithful copy (never an authored narrative such as a published
// genealogy) outside the weak categories. Mirrors scripts/validation/rules.py
// (CONFIRMING_SOURCE_FORMS, WEAK_STANDALONE_CATEGORIES); keep the two in step.
const CONFIRMING_SOURCE_FORMS = new Set(["original", "derivative"]);
const WEAK_STANDALONE_CATEGORIES = new Set(["collaborative_tree", "family_recollection"]);
const PROVEN = new Set(["confirmed", "strong-evidence"]);
const isOriginalRecord = (source) => Boolean(source)
  && CONFIRMING_SOURCE_FORMS.has(source.sourceForm) && !WEAK_STANDALONE_CATEGORIES.has(source.recordCategory);
function earliestRecordYear(person, sources = {}) {
  const years = (person?.events || [])
    .filter((event) => PROVEN.has(event.status) && (event.sourceIds || []).some((id) => isOriginalRecord(sources[id])))
    .map((event) => yearOfDate(event.date))
    .filter(Number.isFinite);
  return years.length ? Math.min(...years) : null;
}

// ---------- Surnames ----------
// A browsable surname index. Portuguese and colonial German names carry devotional and second
// given names ("Maria de Jesus", "Anna Clara"), so a word counts as a surname only when it ends
// someone's name, never starts anyone's name, and is not on the short list below. Spellings that
// differ only by a silent h, y/i or a doubled letter share one entry ("Bohrer / Borer").
const PARTICLES = new Set(["de", "da", "do", "dos", "das", "e", "d'", "del", "della", "van", "von", "der", "zu"]);
const SUFFIXES = new Set(["filho", "filha", "junior", "jr", "sr", "neto", "neta", "sobrinho", "velho", "moco"]);
const NOT_SURNAMES = new Set([
  // devotional names
  "jesus", "conceicao", "santo", "espirito", "deus", "anjos", "luz", "paixao", "assumpcao", "assuncao",
  "piedade", "gloria", "rosario", "dores", "natividade", "trindade", "nazare", "graca", "gracas",
  // second given names that end some women's names in this archive
  "eugenia", "clara", "angelica", "caroline", "margaretha", "francisca", "luiza", "thereza", "tereza",
]);

// Accent- and case-folded text, for name matching.
export const fold = (text) => text.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

function nameTokens(name) {
  return String(name || "")
    .replace(/\(.*?\)|\[.*?\]/g, " ")
    .split(/\s+/)
    .map((token) => token.replace(/[^\p{L}'-]/gu, ""))
    .filter(Boolean);
}

export function surnameKey(token) {
  return fold(token).replace(/h/g, "").replace(/y/g, "i").replace(/(.)\1+/g, "$1");
}

// Tokens after the given name, without particles or generational suffixes.
function tailTokens(name) {
  return nameTokens(name)
    .slice(1)
    .filter((token) => !PARTICLES.has(fold(token)) && !SUFFIXES.has(fold(token)));
}

// The set of surname keys known to the archive, built from every person's name.
function surnameVocabulary(people) {
  const givenNames = new Set();
  const lastWords = new Set();
  for (const person of Object.values(people)) {
    if (isLiving(person)) continue;
    const tokens = nameTokens(person.name);
    if (tokens[0]) givenNames.add(fold(tokens[0]));
    const tail = tailTokens(person.name);
    if (tail.length) lastWords.add(tail[tail.length - 1]);
  }
  const vocabulary = new Set();
  for (const word of lastWords) {
    const folded = fold(word);
    if (givenNames.has(folded) || NOT_SURNAMES.has(folded)) continue;
    vocabulary.add(surnameKey(word));
  }
  return vocabulary;
}

// Surname entries for a set of person ids: [{ key, label, spellings, ids }], most people first.
export function surnameIndex(people, ids, vocabulary = surnameVocabulary(people)) {
  const groups = new Map();
  for (const id of ids) {
    const person = people[id];
    if (!person || isLiving(person)) continue;
    const seen = new Set();
    for (const token of tailTokens(person.name)) {
      const key = surnameKey(token);
      if (!vocabulary.has(key) || seen.has(key)) continue;
      seen.add(key);
      const group = groups.get(key) || { key, spellings: new Map(), ids: [] };
      group.spellings.set(token, (group.spellings.get(token) || 0) + 1);
      group.ids.push(id);
      groups.set(key, group);
    }
  }
  return [...groups.values()]
    .map((group) => {
      const spellings = [...group.spellings.entries()]
        .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
        .map(([spelling]) => spelling);
      return {
        key: group.key,
        label: spellings.slice(0, 2).join(" / "),
        spellings,
        ids: group.ids.sort((a, b) => (people[a]?.name || "").localeCompare(people[b]?.name || "")),
      };
    })
    .sort((a, b) => b.ids.length - a.ids.length || a.label.localeCompare(b.label));
}

// ---------- Branch membership ----------
export function computeBranches({ people, parentsByChild, sources = {} }, config = BRANCHES) {
  // A branch's side is the subject's parent it descends through — found from the tree alone,
  // since the public site withholds a living parent's sex.
  const subjectParents = visibleParents(parentsByChild, SUBJECT_ID);
  const sideParentOf = (branch) =>
    subjectParents.find((id) => branchesThroughParent(parentsByChild, id, config).includes(branch)) || null;
  const vocabulary = surnameVocabulary(people);
  const list = [];
  const personBranches = {};
  const surnameEntries = new Map();
  for (const branch of config) {
    if (!people[branch.rootId]) continue;
    const ancestors = new Set([branch.rootId]);
    const queue = [branch.rootId];
    while (queue.length) {
      for (const parentId of visibleParents(parentsByChild, queue.shift())) {
        if (ancestors.has(parentId) || !people[parentId]) continue;
        ancestors.add(parentId);
        queue.push(parentId);
      }
    }
    const members = new Set(ancestors);
    const collaterals = new Set();
    for (const id of ancestors) {
      for (const child of people[id]?.children || []) {
        if (child.type !== "person" || !child.id || members.has(child.id) || child.id === SUBJECT_ID || !people[child.id]) continue;
        collaterals.add(child.id);
      }
    }
    // A collateral's spouse is part of the family story too (a great-aunt by marriage).
    for (const id of collaterals) {
      members.add(id);
      for (const spouse of people[id]?.spouses || []) if (people[spouse.id]) members.add(spouse.id);
    }
    const years = [...members].map((id) => earliestRecordYear(people[id], sources)).filter(Number.isFinite);
    list.push({
      ...branch,
      name: people[branch.rootId].name,
      sideParentId: sideParentOf(branch),
      members: [...members].sort(),
      earliestYear: years.length ? Math.min(...years) : null,
    });
    surnameEntries.set(branch.key, surnameIndex(people, members, vocabulary));
    for (const id of members) (personBranches[id] ||= []).push(branch.key);
  }
  // The few surnames that identify each branch on its card: its own commonest surnames,
  // preferring those found in no other branch (Silva and Ferreira recur everywhere).
  for (const branch of list) {
    const ownSurname = surnameKey(branch.label);
    const elsewhere = new Set(list.filter((other) => other !== branch).flatMap((other) => surnameEntries.get(other.key).map((entry) => entry.key)));
    const candidates = surnameEntries.get(branch.key).filter((entry) => entry.key !== ownSurname);
    branch.surnames = [
      ...candidates.filter((entry) => !elsewhere.has(entry.key)),
      ...candidates.filter((entry) => elsewhere.has(entry.key)),
    ].slice(0, 4).map((entry) => entry.spellings[0]);
  }
  return { list, byKey: Object.fromEntries(list.map((branch) => [branch.key, branch])), personBranches, vocabulary };
}

// The branches grouped by side (the two grandparents of each parent), in branch order; a
// branch whose side cannot be traced sits in a group of its own at the end.
export function branchSides(info) {
  const groups = [];
  for (const branch of info.list) {
    const group = branch.sideParentId && groups.find((entry) => entry.parentId === branch.sideParentId);
    if (group) group.branches.push(branch);
    else groups.push({ parentId: branch.sideParentId, branches: [branch] });
  }
  return [...groups.filter((group) => group.parentId), ...groups.filter((group) => !group.parentId)];
}

// ---------- Scope (the viewer's choice of branches) ----------
// The chosen branches in branch order; an empty scope (everything) means all of them.
export const chosenBranches = (info, scope) =>
  scope.size ? info.list.filter((branch) => scope.has(branch.key)) : info.list;
// A scope is a Set of branch keys; the empty set means "everything". Choosing every branch is
// the same as everything, so it normalises to the empty set.
export function normaliseScope(keys, info) {
  const valid = new Set([...keys].filter((key) => info.byKey[key]));
  return valid.size === info.list.length ? new Set() : valid;
}

export function parseScope(text, info) {
  if (typeof text !== "string" || !text.trim() || text.trim() === "all") return new Set();
  return normaliseScope(text.split(",").map((key) => key.trim().toLowerCase()), info);
}

// Branch order, so a shared link reads the same however the boxes were ticked.
export function serialiseScope(scope, info) {
  if (!scope.size) return "all";
  return chosenBranches(info, scope).map((branch) => branch.key).join(",");
}

export function inScope(info, scope, personId) {
  if (!scope.size) return true;
  return (info.personBranches[personId] || []).some((key) => scope.has(key));
}

// Where a scoped tree starts: one grandparent; for both grandparents on one side, their child
// (the subject's parent); anything wider starts at the subject, as the full tree does.
export function scopeRoot(info, scope) {
  if (!scope.size) return SUBJECT_ID;
  const chosen = chosenBranches(info, scope);
  if (chosen.length === 1) return chosen[0].rootId;
  const parents = new Set(chosen.map((branch) => branch.sideParentId));
  return parents.size === 1 && !parents.has(null) ? [...parents][0] : SUBJECT_ID;
}

// How many people the chosen branches hold; everything is all the branches together — the living
// subject and parents belong to none, so they are never counted as traced.
export function scopeSize(info, scope) {
  return new Set(chosenBranches(info, scope).flatMap((branch) => branch.members)).size;
}

// What a shared link's message says: which families, how many people, and the earliest year an
// original record reaches (null when none of them has one). The app turns this into words.
export function shareSummary(info, scope) {
  const chosen = chosenBranches(info, scope);
  const years = chosen.map((branch) => branch.earliestYear).filter(Number.isFinite);
  return {
    everything: !scope.size,
    lines: info.list.length,
    labels: chosen.map((branch) => branch.label),
    people: scopeSize(info, scope),
    year: years.length ? Math.min(...years) : null,
  };
}

// ---------- What's new ----------
// The branches an update touches: through the people it links, and the people linked to the
// records it links. An update that touches no branch (a site-wide note) belongs to every scope.
export function entryBranches(entry, info, sources = {}) {
  const ids = [...(Array.isArray(entry?.links) ? entry.links : []), entry?.primary].filter((id) => typeof id === "string");
  const keys = new Set();
  for (const id of ids) {
    const people = /^P-\d+$/.test(id) ? [id] : sources[id]?.linkedPeople || [];
    for (const personId of people) for (const key of info.personBranches[personId] || []) keys.add(key);
  }
  return keys;
}

export const keysInScope = (keys, scope) => !scope.size || !keys.size || [...keys].some((key) => scope.has(key));

// Curated entries (milestones, corrections, new people) drive the unread badge — the same rule
// that sends a notification. Routine document additions never count.
export const isCurated = (entry) => Boolean(entry) && (entry.kind || "document") !== "document";
export const updateKey = (entry) => `${entry.date || ""}|${entry.title || ""}`;
// The feed's order: newest first (a copy; the input is left as it was).
export const sortUpdates = (list) =>
  [...list].sort((a, b) => String(b.date || "").localeCompare(String(a.date || "")));

// ---------- Device settings (localStorage keys) ----------
// Shared with design/mockups/capture.mjs, which seeds them for the screenshots.
export const LANG_STORAGE_KEY = "armond-viewer-lang";
// Set once the first-run guide has been shown, so it never auto-opens again (the
// "? Help" button always reopens it on demand). Bump the suffix to re-introduce it.
export const GUIDE_STORAGE_KEY = "armond-viewer-guide-seen-v1";
// The family branches a viewer chose ("all" or e.g. "muniz,bohrer"); absent until the
// first-visit picker has been answered.
export const BRANCH_STORAGE_KEY = "armond-viewer-branches";
// The curated What's new entries this device has already seen, for the unread badge.
export const UPDATES_SEEN_KEY = "armond-updates-seen-v1";
// Appearance: "auto" (follow the device's light or dark setting), "light" or "dark". Absent means
// auto. index.html and terms.html read the same key in their pre-paint script.
export const THEME_STORAGE_KEY = "armond-viewer-theme";
export const THEME_CHOICES = ["auto", "light", "dark"];

// The theme to draw: the visitor's choice, else the device's setting (anything unknown is auto).
export const resolveTheme = (choice, deviceDark) =>
  (choice === "light" || choice === "dark" ? choice : deviceDark ? "dark" : "light");

// ---------- Family Story ----------
// The story is written as four "## RIVER …" chapters (in Portuguese "## RIO …"). For a scoped
// reader: the opening, the chosen rivers, the closing chapters, then the other rivers.
const RIVER_NUMBERS = { one: 1, two: 2, three: 3, four: 4, um: 1, dois: 2, tres: 3, quatro: 4 };
const RIVER_HEADING = /^##\s+(?:RIVER|RIO)\s+(\p{L}+)/iu;

export function storyChapters(text) {
  const chapters = [];
  let current = null;
  for (const line of String(text || "").split("\n")) {
    if (/^## /.test(line) || !current) {
      current = { lines: [], river: null };
      chapters.push(current);
      const match = line.match(RIVER_HEADING);
      if (match) current.river = RIVER_NUMBERS[fold(match[1])] || null;
    }
    current.lines.push(line);
  }
  return chapters.map((chapter) => ({ river: chapter.river, text: chapter.lines.join("\n").replace(/\s+$/, "") }));
}

export function reorderStory(text, rivers) {
  if (!rivers.length) return text;
  const chapters = storyChapters(text);
  const first = chapters.findIndex((chapter) => chapter.river);
  if (first < 0) return text;
  const tail = chapters.slice(first);
  return [
    ...chapters.slice(0, first),
    ...tail.filter((chapter) => chapter.river && rivers.includes(chapter.river)),
    ...tail.filter((chapter) => !chapter.river),
    ...tail.filter((chapter) => chapter.river && !rivers.includes(chapter.river)),
  ]
    .map((chapter) => chapter.text)
    .filter(Boolean)
    .join("\n\n");
}
