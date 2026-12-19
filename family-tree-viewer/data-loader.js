import { load as parseYaml } from "./vendor/js-yaml.mjs";
import {
  branchesThroughParent,
  dateYear,
  isLiving,
  isVisibleRelationship,
  SUBJECT_ID,
  visibleParents,
  yearOfDate,
} from "./branches.js";

// Each kind lives in data/<kind>/ (sources one level deeper, by category).
const ENTITY_KINDS = ["people", "families", "events", "places", "sources", "fan"];

const DATA_ROOT = "../data";
// evidence/ lives at the repository root; the viewer is one level below it. The
// Pages build rewrites this (and DATA_ROOT) to "." since it serves the viewer from
// the site root with evidence/ beside it.
const EVIDENCE_ROOT = "..";
const INDEX_PATH = "./entity-index.json";
// The Pages build ships every published entity in one file and sets this to "./data/bundle.json",
// so a visit loads the archive in one request; a local checkout has no bundle and reads the
// index and one YAML file per entity.
const DATA_BUNDLE = null;

// Sources live in category subfolders (data/sources/<category>/); map the ID
// prefix back to its folder so the viewer fetches the right file.
const SOURCE_DIR = {
  CIV: "civil",
  GOV: "government",
  PAR: "parish",
  PRB: "probate",
  NWS: "newspapers",
  PUB: "publications",
  REC: "family-recollection",
};
// Every source ID prefix the viewer can route (links, the assistant, What's new, the guide).
export const SOURCE_PREFIXES = Object.keys(SOURCE_DIR);

function entityPath(kind, id) {
  if (kind === "sources") {
    const sub = SOURCE_DIR[id.slice(0, 3)];
    if (!sub) throw new Error(`Unknown source category for ${id}`);
    return `${DATA_ROOT}/sources/${sub}/${id}.yaml`;
  }
  return `${DATA_ROOT}/${kind}/${id}.yaml`;
}

// A plain object: the only document shape the loader accepts at its top level.
const isMapping = (value) => Boolean(value) && typeof value === "object" && !Array.isArray(value);

// Refuse an entity that does not carry the identifier it was read under.
function expectId(entity, id, message) {
  if (!entity || entity.id !== id) throw new Error(message);
}

// The response for path, or an error naming its HTTP status. `cache` is the fetch cache mode; the
// default "no-cache" still revalidates every request, so an unchanged file costs a 304, not a download.
async function fetchOk(path, cache = "no-cache") {
  const response = await fetch(path, { cache });
  if (!response.ok) {
    throw new Error(`Unable to read ${path}: HTTP ${response.status}`);
  }
  return response;
}

const fetchJson = async (path) => (await fetchOk(path)).json();

// A YAML mapping (null for any other document).
export async function fetchYaml(path, { cache = "no-cache" } = {}) {
  const parsed = parseYaml(await (await fetchOk(path, cache)).text());
  return isMapping(parsed) ? parsed : null;
}

async function loadEntityIndex() {
  const index = await fetchJson(INDEX_PATH);
  if (!isMapping(index)) {
    throw new Error("The entity index is invalid.");
  }
  return index;
}

async function loadEntityType(kind, index) {
  const ids = index[kind];
  if (!Array.isArray(ids)) {
    throw new Error(`The entity index does not contain a valid ${kind} list.`);
  }

  const entries = await Promise.all(
    ids.map(async (id) => {
      const entity = await fetchYaml(entityPath(kind, id));
      expectId(entity, id, `Entity ${id} is missing or does not match its indexed identifier.`);
      return [id, entity];
    }),
  );
  return Object.fromEntries(entries);
}

export function evidenceHref(path) {
  if (typeof path !== "string") return null;
  const clean = path.trim();
  // Only expose genuine preserved evidence files, never internal repository
  // documents referenced as a source's repository_path (e.g. STATUS.md).
  if (!/^evidence\//.test(clean)) return null;
  // Stored paths are repository-root relative; resolve them against EVIDENCE_ROOT.
  return `${EVIDENCE_ROOT}/${clean}`;
}

// A trimmed, non-empty string, or null.
const trimmedText = (value) => (typeof value === "string" && value.trim() ? value.trim() : null);
// The string entries of an ID list (an absent list has none).
const stringIds = (list) => (list || []).filter((id) => typeof id === "string");
// The person IDs of a family's partners.
const partnerIdsOf = (family) => stringIds((family.partners || []).map((partner) => partner?.person_id));

// Project research notes as bilingual pairs { en, pt }. `text` is the English
// base (always present); `text_pt` is the optional Portuguese translation. The
// viewer resolves which to show from the active locale. A bare string note (or a
// note without a translation) yields { en, pt: null }.
function noteTexts(notes) {
  if (!Array.isArray(notes)) return [];
  return notes
    .map((note) => {
      if (typeof note === "string") return { en: note.trim(), pt: null };
      if (note && typeof note.text === "string") return { en: note.text.trim(), pt: trimmedText(note.text_pt) };
      return { en: "", pt: null };
    })
    .filter((note) => note.en);
}

function sourceIdsFromPerson(person) {
  const ids = new Set();
  for (const entry of [...(person.name_variants || []), ...(person.occupations || []), ...(person.notes || [])]) {
    for (const id of stringIds(entry?.source_ids)) ids.add(id);
  }
  return ids;
}

// Every kind's entities from the site's bundle, checked as strictly as the per-file path.
async function loadBundle() {
  const bundle = await fetchJson(DATA_BUNDLE);
  return ENTITY_KINDS.map((kind) => {
    const entities = bundle?.[kind];
    if (!isMapping(entities)) {
      throw new Error(`The data bundle does not contain a valid ${kind} map.`);
    }
    for (const [id, entity] of Object.entries(entities)) {
      expectId(entity, id, `Entity ${id} does not match its bundled identifier.`);
    }
    return entities;
  });
}

export async function loadTreeData() {
  const kinds = DATA_BUNDLE
    ? await loadBundle()
    : await loadEntityIndex().then((index) => Promise.all(ENTITY_KINDS.map((kind) => loadEntityType(kind, index))));
  const [people, families, events, places, sources, fan] = kinds;
  return projectTreeData({ people, families, events, places, sources, fan });
}

// ---------- Source ordering ----------
// The vital event types in life order. A person's own records rank by it (0–4; any other event
// type 5), and a source's vital rank is its 1-based position (birth 1 · baptism 2 · marriage 3 ·
// death 4 · burial 5; any other event type 6).
const VITAL_ORDER = ["birth", "baptism", "marriage", "death", "burial"];
const vitalRank = (type) => VITAL_ORDER.indexOf(type) + 1 || 6;
// Every vital but marriage has exactly one subject: its principal.
const SINGLE_SUBJECT_VITALS = new Set(VITAL_ORDER.filter((type) => type !== "marriage"));
// A source's vital rank inferred from its record type/title, tried in VITAL_ORDER. Used so a
// vital certificate with NO modelled event of its own — e.g. a collateral child's birth/death
// record that only names the person as a parent — still sorts by its life-event type instead of
// dropping to the bottom of the "mentions" group.
const VITAL_KEYWORDS = {
  birth: /(birth|nascimento|nascid|\bnasc)/i,
  baptism: /(bapti|batism|baptis|christen)/i,
  marriage: /(marriage|casamento|matrim|wedding|banns|proclama|cons[óo]rcio)/i,
  death: /(death|[óo]bito|falec|defun)/i,
  burial: /(burial|sepult|enterr|funeral)/i,
};
const vitalFromText = (source) => {
  const text = `${source.record_type || ""} ${source.title || ""} ${source.title_pt || ""}`;
  const type = VITAL_ORDER.find((vital) => VITAL_KEYWORDS[vital].test(text));
  return type ? vitalRank(type) : null;
};
// The year a source sorts by within its rank: a date's earliest year (a "before" date gives none).
const sortYear = (date) => (date?.kind === "before" ? null : yearOfDate(date));
// The vital certificates: civil and parish registrations.
const VITAL_CATS = new Set(["civil_registration", "parish_register"]);
// Ordering of the "context" group (records neither about the person's own life nor
// vital certificates that merely mention them): closest-to-a-life-event first (probate/
// inventory), then the civic/administrative layer, then press / compilations /
// family recollection last.
const CONTEXT_RANK = {
  court_or_probate: 1, government_record: 2, official_index: 3, census: 4,
  military: 5, immigration: 6, naturalisation: 6, cemetery: 7, institutional_record: 8,
  newspaper: 9, published_genealogy: 10, collaborative_tree: 11, family_recollection: 12,
  other: 13,
};

// Pure projection from parsed entities to the viewer's presentation model.
// Side-effect free (no fetch, no DOM) so it can be unit-tested under Node.
export function projectTreeData({ people, families, events, places, sources, fan = {} }) {
  const personEvents = {};
  const personSourceIds = {};
  const personSourceRank = {};
  const parentsByChild = {};
  const eventViews = {};

  for (const personId of Object.keys(people)) {
    personEvents[personId] = [];
    personSourceIds[personId] = sourceIdsFromPerson(people[personId]);
  }

  for (const [sourceId, source] of Object.entries(sources)) {
    for (const personId of source.linked_people || []) {
      if (personSourceIds[personId]) personSourceIds[personId].add(sourceId);
    }
  }

  for (const [eventId, event] of Object.entries(events)) {
    const place = event.place_id ? places[event.place_id] : null;
    const placeName = place?.preferred_name || event.place_text || null;
    const eventView = {
      id: eventId,
      type: event.event_type || "other",
      date: event.date || null,
      place: placeName ? { id: event.place_id || null, name: placeName } : null,
      status: event.status || "unknown",
      sourceIds: stringIds(event.source_ids),
    };
    eventViews[eventId] = eventView;

    for (const participant of event.participants || []) {
      const personId = participant?.person_id;
      if (!personEvents[personId]) continue;
      // Anyone named in the event keeps its sources...
      for (const sourceId of eventView.sourceIds) personSourceIds[personId].add(sourceId);
      // ...but the event only belongs on a person's own timeline when they are
      // its subject: the principal (birth, death, baptism, burial) or a
      // spouse/partner (marriage). A "parent", "witness" or "informant" role
      // means they are merely referenced — e.g. named as a parent in a child's
      // death record — not that it is their own event.
      const role = participant?.role;
      // The event is the person's OWN when they are its principal, or a spouse/partner in a
      // shared/couple event (marriage, a marriage provision typed "other", residence, …). But
      // a single-subject vital (death, birth, baptism, burial) has exactly one subject: the
      // principal. A spouse's role in one — e.g. the widow named in her late husband's death —
      // is context (its source stays linked to her above), and must NOT appear as her own
      // event, or she reads as having died (or been born) twice.
      const isOwn =
        role === "principal" ||
        ((role === "spouse" || role === "partner") && !SINGLE_SUBJECT_VITALS.has(event.event_type));
      if (isOwn) {
        personEvents[personId].push({ ...eventView, role });
        // Per-person source ordering: a person's OWN vital records (birth/baptism,
        // marriage, death) rank first, by vital type. Every other record — one that
        // only mentions them (a child's or relative's event) — falls back in the
        // sort to the source's own vital rank + 10.
        const typeRank = vitalRank(event.event_type) - 1;
        const rankMap = (personSourceRank[personId] ||= {});
        for (const sourceId of eventView.sourceIds) {
          if (typeRank < (rankMap[sourceId] ?? 999)) rankMap[sourceId] = typeRank;
        }
      }
    }
  }

  // Each family's modelled children on a link that is not rejected (a child whose every
  // parent link is rejected is kept in the data as history, never on a roster).
  const visibleChildIdsByFamily = {};
  for (const [familyId, family] of Object.entries(families)) {
    visibleChildIdsByFamily[familyId] = [];
    for (const child of family.children || []) {
      const childId = child?.person_id;
      if (!childId) continue;
      if (!parentsByChild[childId]) parentsByChild[childId] = [];
      const linksBefore = parentsByChild[childId].length;

      const relationships = child.parent_relationships || [];
      if (relationships.length) {
        for (const relationship of relationships) {
          const parentId = relationship?.parent_id;
          if (!parentId) continue;
          parentsByChild[childId].push({ familyId, parentId, status: relationship.status || "unknown" });
          const sourceIds = stringIds(relationship.source_ids);
          if (personSourceIds[parentId]) {
            for (const sourceId of sourceIds) personSourceIds[parentId].add(sourceId);
          }
          if (personSourceIds[childId]) {
            for (const sourceId of sourceIds) personSourceIds[childId].add(sourceId);
          }
        }
      } else {
        for (const parentId of child.parent_ids || []) {
          parentsByChild[childId].push({ familyId, parentId, status: child.status || "unknown" });
        }
      }
      const links = parentsByChild[childId].slice(linksBefore);
      if (!links.length || links.some(isVisibleRelationship)) visibleChildIdsByFamily[familyId].push(childId);
    }
  }

  // Marriage events by family, and each person's spouses, so the viewer can
  // present couples rather than a bare pedigree of individuals.
  const marriageIds = Object.keys(events).filter((eventId) => events[eventId].event_type === "marriage");
  const marriageByFamily = {};
  const spousesByPerson = {};
  for (const personId of Object.keys(people)) spousesByPerson[personId] = [];

  for (const [familyId, family] of Object.entries(families)) {
    const partnerIds = partnerIdsOf(family);

    for (const partnerId of partnerIds) {
      if (!spousesByPerson[partnerId]) continue;
      for (const otherId of partnerIds) {
        if (otherId !== partnerId) spousesByPerson[partnerId].push({ spouseId: otherId, familyId });
      }
    }

    if (partnerIds.length < 2) continue;
    const marriageId = marriageIds.find((eventId) => {
      const spouseIds = (events[eventId].participants || [])
        .filter((participant) => participant?.role === "spouse")
        .map((participant) => participant.person_id);
      return spouseIds.length >= 2 && partnerIds.every((id) => spouseIds.includes(id));
    });
    const marriage = eventViews[marriageId];
    if (marriage) {
      marriageByFamily[familyId] = { date: marriage.date, place: marriage.place?.name || null, status: marriage.status };
    }
  }

  const fileKind = (p) => {
    if (typeof p !== "string") return null;
    const ext = p.split("?")[0].split(".").pop().toLowerCase();
    if (ext === "pdf") return "pdf";
    if (["jpg", "jpeg", "png", "tif", "tiff", "gif", "webp"].includes(ext)) return "image";
    return "other";
  };
  // Sort multi-page document scans into reading order regardless of which page is the
  // primary `digital_file`: pad every run of digits so "p2" < "p10" and "page-01" <
  // "page-02" sort numerically (e.g. gen1 < p2 < p10; 1867-p5 < 1881-embargos). The
  // extension is dropped first, so an unnumbered first page "X.jpg" precedes "X-p2.jpg"
  // ("." would otherwise sort after "-").
  const naturalPageKey = (p) =>
    (typeof p === "string" ? p : "").replace(/\.[^./]+$/, "").replace(/\d+/g, (n) => n.padStart(6, "0"));
  // A record's pages in reading order. The site build renders a multi-page PDF into page
  // images (`rendered_pages`; iOS draws only a PDF's first page), each with an optional
  // caption ("p. 312"); the local viewer, reading the repository directly, keeps the PDF.
  // A page whose path is not a published evidence file (a privately held scan) is left out.
  const pagesOf = (record) =>
    [record.digital_file, ...(record.additional_pages || [])]
      .filter((ref) => typeof ref?.path === "string")
      .sort((a, b) => naturalPageKey(a.path).localeCompare(naturalPageKey(b.path)))
      .flatMap((ref) => {
        const rendered = (Array.isArray(ref.rendered_pages) ? ref.rendered_pages : []).filter((page) => typeof page?.path === "string");
        if (!rendered.length) return [{ url: evidenceHref(ref.path), fileType: fileKind(ref.path) }];
        return rendered.map((page) => ({
          url: evidenceHref(page.path),
          fileType: "image",
          label: trimmedText(page.label),
          labelPt: trimmedText(page.label_pt),
        }));
      })
      .filter((page) => page.url);
  // The reader-facing fields a source and a FAN reference share; `rawPath` is the file the
  // record's download link offers.
  const recordView = (id, record, rawPath) => ({
    id,
    title: record.title || id,
    titlePt: trimmedText(record.title_pt),
    recordCategory: typeof record.record_category === "string" ? record.record_category : null,
    transcription: trimmedText(record.transcription),
    transcriptionPt: trimmedText(record.transcription_pt),
    abstract: trimmedText(record.abstract),
    abstractPt: trimmedText(record.abstract_pt),
    file: evidenceHref(rawPath),
    fileType: fileKind(rawPath),
    pages: pagesOf(record),
    url: trimmedText(record.repository?.url),
  });
  // A source is flagged as an "uncertain reading" only when a CORE genealogical
  // fact could not be read — recorded explicitly per source as
  // `reading_reliability: partial`. Peripheral gap markers (a witness's bairro, an
  // attesting doctor's initial, an ID digit, a spelling variant) stay inline in the
  // transcript but do NOT brand the whole record; those sources are `complete`.
  const sourceView = Object.fromEntries(
    Object.entries(sources).map(([sourceId, source]) => [sourceId, {
      ...recordView(sourceId, source, source.digital_file?.path || source.repository?.repository_path || null),
      sourceForm: typeof source.source_form === "string" ? source.source_form : null,
      quality: typeof source.information_quality === "string" ? source.information_quality : null,
      limitation: trimmedText(source.reliability?.limitations),
      involvesLiving: (source.linked_people || []).some((pid) => isLiving(people[pid])),
      // Who the record is about — lets the viewer file a "What's new" document under a
      // family branch.
      linkedPeople: (source.linked_people || []).filter((pid) => typeof pid === "string" && people[pid]),
      uncertain: source.reading_reliability === "partial",
    }]),
  );

  // FAN / context references: records where a person appears only in a
  // functional role (witness, appraiser, creditor, attorney, party, co-owner).
  // Projected per person from each reference's participants.
  const fanByPerson = {};
  const fanView = Object.fromEntries(
    Object.entries(fan).map(([fanId, ref]) => {
      const view = { ...recordView(fanId, ref, ref.digital_file?.path || null), place: trimmedText(ref.event_place_text) };
      for (const participant of ref.participants || []) {
        const personId = participant?.person_id;
        if (!personId) continue;
        (fanByPerson[personId] ||= []).push({ ...view, role: trimmedText(participant.role) });
      }
      return [fanId, view];
    }),
  );

  // Siblings and children, per person, from each family's child roster: modelled
  // children (P- entities) plus documented_children (attested but not modelled).
  // Children come from the families where a person is a partner; siblings from the
  // family where they are a child (the roster minus themselves). Possibly-living
  // people are omitted entirely — only clearly deceased people appear.
  const siblingsByPerson = {};
  const childrenByPerson = {};
  for (const personId of Object.keys(people)) {
    siblingsByPerson[personId] = [];
    childrenByPerson[personId] = [];
  }
  for (const [familyId, family] of Object.entries(families)) {
    const partnerIds = partnerIdsOf(family);
    const modelledChildIds = stringIds(visibleChildIdsByFamily[familyId]);
    const documented = (family.documented_children || [])
      .filter((entry) => entry && typeof entry.name === "string" && entry.name.trim())
      .map((entry) => ({
        type: "documented",
        name: entry.name.trim(),
        lifespan: trimmedText(entry.lifespan),
        note: trimmedText(entry.note),
        sourceIds: stringIds(entry.source_ids),
      }));
    // The family's child roster: deceased modelled children plus documented ones.
    const childRoster = [];
    for (const childId of modelledChildIds) {
      const child = people[childId];
      if (!child || isLiving(child)) continue;
      childRoster.push({ type: "person", id: childId, name: child.preferred_name || childId });
    }
    for (const entry of documented) childRoster.push({ ...entry });
    // Children: each partner gets the whole roster.
    for (const partnerId of partnerIds) {
      if (!childrenByPerson[partnerId]) continue;
      for (const child of childRoster) childrenByPerson[partnerId].push({ ...child });
    }
    // Siblings: each modelled child gets the roster minus themselves.
    for (const meId of modelledChildIds) {
      if (!siblingsByPerson[meId]) continue;
      for (const child of childRoster) {
        if (child.type === "person" && child.id === meId) continue;
        siblingsByPerson[meId].push({ ...child });
      }
    }
  }

  // Life-event ordering for a person's sources: rank by the earliest life event
  // the source documents (birth → baptism → marriage → death → burial → other
  // direct), then supporting/contextual records last; ties broken by year then ID.
  const eventsBySource = {};
  for (const event of Object.values(events)) {
    for (const sid of stringIds(event.source_ids)) (eventsBySource[sid] ||= []).push(event);
  }
  const sourceRank = {};
  const sourceYear = {};
  for (const [sid, source] of Object.entries(sources)) {
    const linked = eventsBySource[sid] || [];
    let year = null;
    for (const event of linked) {
      const y = sortYear(event.date);
      if (y && (year === null || y < year)) year = y;
    }
    // Rank a source by its OWN record type first (what certificate it IS — birth /
    // baptism / marriage / death), so a death cert linked to a corroborating birth
    // event, or a baptism modelled internally as a "birth" event, still sorts by the
    // certificate itself rather than by the minimum rank of its linked events. Fall
    // back to the linked events, then 6 (no vital type).
    sourceRank[sid] = vitalFromText(source) ?? Math.min(6, ...linked.map((event) => vitalRank(event.event_type)));
    if (year === null) year = sortYear(source.event_date) ?? sortYear(source.registration_date);
    sourceYear[sid] = year ?? 9999;
  }

  // A person is flagged only for genuine, localisable signals: a source whose
  // transcription carries an unresolved reading, or a note that explicitly
  // records a conflict. Name variants alone are not a conflict.
  const conflictTerms = ["conflict", "unresolved"];

  // Derived biography: a structured, language-agnostic summary of a person built
  // purely from their vital events, relationships and occupations, so the viewer
  // can render a narrative that never drifts from the data and never fabricates.
  // A year comes only from a date's structured fields (see dateYear): the free text of
  // an unknown date may quote a rejected lead or another record's year.
  const shownYear = (d) => dateYear(d)?.year ?? null;
  const isBrazil = (place) => typeof place === "string" && /brazil|brasil/i.test(place);
  const isCertainKind = (d) => d && (d.kind === "exact" || d.kind === "month" || d.kind === "year");

  // Kinship shortest path from the repository subject (Ahnentafel 1) to each
  // person, so a detail card can show "how this person connects to me". Because
  // the tree is the subject's ancestry, these paths are almost always a clean
  // upward parent chain.
  const adjacency = {};
  const addEdge = (a, b, kind) => {
    (adjacency[a] ||= []).push({ id: b, kind });
  };
  // A rejected parentage edge is kept for the record but never joins two people.
  for (const [childId, parentRels] of Object.entries(parentsByChild)) {
    for (const rel of parentRels) {
      if (!isVisibleRelationship(rel)) continue;
      addEdge(childId, rel.parentId, "parent"); // child → parent
      addEdge(rel.parentId, childId, "child"); // parent → child
    }
  }
  for (const [pid, list] of Object.entries(spousesByPerson)) {
    for (const s of list) addEdge(pid, s.spouseId, "spouse");
  }
  const pred = {};
  const predEdge = {};
  if (people[SUBJECT_ID]) {
    const queue = [SUBJECT_ID];
    const seen = new Set([SUBJECT_ID]);
    while (queue.length) {
      const cur = queue.shift();
      for (const nb of adjacency[cur] || []) {
        if (seen.has(nb.id)) continue;
        seen.add(nb.id);
        pred[nb.id] = cur;
        predEdge[nb.id] = nb.kind; // relation from pred[nb.id] → nb.id
        queue.push(nb.id);
      }
    }
  }
  // The side of the family a line runs through, from the tree: the branch whose grandparent
  // heads that parent's line (BRANCHES names each one's side). The public site withholds the
  // living parents' sex, so it cannot be read from them; a parent's recorded sex is only the
  // fallback for a tree without those branches.
  const sideOf = (parentId) => {
    const sides = new Set(branchesThroughParent(parentsByChild, parentId).map((branch) => branch.side).filter(Boolean));
    if (sides.size === 1) return [...sides][0];
    if (sides.size > 1) return null;
    const sex = people[parentId]?.sex;
    return sex === "male" ? "paternal" : sex === "female" ? "maternal" : null;
  };
  const lineageOf = (targetId) => {
    if (targetId === SUBJECT_ID || !(targetId in pred)) return null;
    const rev = [];
    let cur = targetId;
    while (cur !== SUBJECT_ID) {
      rev.push({ id: cur, edge: predEdge[cur] });
      cur = pred[cur];
    }
    rev.reverse();
    const ids = [SUBJECT_ID, ...rev.map((r) => r.id)];
    const edges = rev.map((r) => r.edge); // edges[i]: ids[i] → ids[i+1]
    let relationship;
    if (edges.every((e) => e === "parent")) {
      relationship = { kind: "ancestor", degree: edges.length, side: sideOf(ids[1]) };
    } else {
      relationship = { kind: "related" };
    }
    return { ids, relationship };
  };

  const buildBiography = (personId) => {
    const person = people[personId];
    const evs = personEvents[personId] || [];
    const principal = (types) =>
      evs.find((e) => types.includes(e.type) && e.role === "principal");
    const birthOwn = principal(["birth"]);
    const baptismOwn = principal(["baptism"]);
    const deathOwn = principal(["death"]);
    const burialOwn = principal(["burial"]);
    const birthEv = birthOwn || baptismOwn;
    const deathEv = deathOwn || burialOwn;
    const marriages = (spousesByPerson[personId] || [])
      .map((s) => {
        const m = marriageByFamily[s.familyId] || null;
        return {
          spouse: people[s.spouseId]?.preferred_name || null,
          date: m?.date || null,
          place: m?.place || null,
        };
      })
      .filter((m) => m.spouse);
    const children = (childrenByPerson[personId] || []).map((c) => c.name).filter(Boolean);
    const occupations = (person.occupations || [])
      .map((o) => (typeof o.value === "string" ? o.value.trim() : ""))
      .filter(Boolean);

    let birth = null;
    if (birthEv) {
      const place = birthEv.place?.name || null;
      let emigratedToBrazil = false;
      if (place && !isBrazil(place)) {
        emigratedToBrazil = evs.some((e) => e !== birthEv && isBrazil(e.place?.name));
      }
      birth = {
        date: birthEv.date || null,
        place,
        parents: [...new Set(visibleParents(parentsByChild, personId).map((id) => people[id]?.preferred_name).filter(Boolean))],
        emigratedToBrazil,
      };
    }
    let death = null;
    if (deathEv) {
      // The age at death, from the first event of each pair whose date gives a year: a birth
      // dated only in free text falls back to the baptism (and a death to the burial), which
      // makes the age approximate.
      const withYear = (...candidates) => candidates.find((e) => e && shownYear(e.date) !== null) || null;
      const fromEv = withYear(birthOwn, baptismOwn);
      const toEv = withYear(deathOwn, burialOwn);
      const by = fromEv ? shownYear(fromEv.date) : null;
      const dy = toEv ? shownYear(toEv.date) : null;
      let age = null;
      if (by && dy && dy >= by && dy - by < 120) {
        const exact = fromEv === birthEv && toEv === deathEv && isCertainKind(fromEv.date) && isCertainKind(toEv.date);
        age = { years: dy - by, approx: !exact };
      }
      death = { date: deathEv.date || null, place: deathEv.place?.name || null, age };
    }

    const empty =
      !birth && !death && marriages.length === 0 && children.length === 0 && occupations.length === 0;
    if (empty) return { sparse: true };
    return {
      sex: person.sex || "unknown",
      birth,
      // parentsOnly drives the "recorded as the parent of …" lead when there is no
      // birth event but the person is known only through their children.
      parentsOnly: !birth && marriages.length === 0 && children.length > 0,
      marriages,
      children,
      occupations,
      death,
    };
  };

  // FONTES ordering rule (owner-defined): a person's OWN records first
  // (birth/baptism, then marriage, then death), then the birth/baptism/marriage/
  // death certificates (civil/parish) that only MENTION them (e.g. a child's),
  // and finally everything else — probate, published genealogy (PUB), government
  // (GOV), newspaper, … that is not the person's own record — LAST.
  //   0–4    own record, by vital type (birth/baptism, marriage, death)
  //   11–16  a civil/parish vital certificate that only mentions them, by vital type
  //   30     non-vital context not about the person (probate, PUB, GOV, press, …)
  // `ownRank` is the person's own-record rank by source (personSourceRank).
  const orderRank = (ownRank, sid) => {
    if (ownRank[sid] !== undefined) return ownRank[sid];               // own: birth/baptism→marriage→death→burial
    const cat = (sources[sid] || {}).record_category;
    if (VITAL_CATS.has(cat)) return 10 + (sourceRank[sid] ?? 6);       // mention: by vital type (same order)
    return 30 + (CONTEXT_RANK[cat] ?? 20);                             // context: probate → civic → press → recollection
  };
  // The three FONTES tiers, exposed as an explicit per-person label so the
  // viewer can head each group without re-deriving the rank logic:
  //   own      → the person's OWN records         (rank 0–4)
  //   mention  → vital certificates that only NAME them (rank 11–16)
  //   context  → everything else, not about them   (rank 30)
  const groupOf = (rank) => (rank < 10 ? "own" : rank < 30 ? "mention" : "context");

  const peopleView = {};

  for (const [personId, person] of Object.entries(people)) {
    const identity = {
      id: personId,
      name: person.preferred_name || personId,
      privacy: person.privacy || "unknown",
      sex: person.sex || "unknown",
    };
    const nationality = trimmedText(person.nationality);

    if (isLiving(person)) {
      // A living person is an explicit allow-list: who they are, their nationality and how
      // many records mention them. Every list is empty and every narrative field null, so a
      // field added to the full view below stays withheld from the living by default.
      peopleView[personId] = {
        ...identity,
        biography: null,
        lineage: null,
        connection: null,
        connectionPt: null,
        nationality,
        nameVariants: [],
        events: [],
        sourceCount: personSourceIds[personId].size,
        sources: [],
        spouses: [],
        occupations: [],
        notes: [],
        profile: null,
        profilePt: null,
        siblings: [],
        children: [],
        fanReferences: [],
        hasConflict: false,
      };
      continue;
    }

    const ownRank = personSourceRank[personId] || {};
    const rank = new Map([...personSourceIds[personId]].map((sid) => [sid, orderRank(ownRank, sid)]));
    const sourceIds = [...rank.keys()].sort(
      (a, b) =>
        rank.get(a) - rank.get(b) ||
        (sourceYear[a] ?? 9999) - (sourceYear[b] ?? 9999) ||
        a.localeCompare(b),
    );
    const notes = noteTexts(person.notes || []);
    const conflictText = notes
      .map((note) => `${note.en} ${note.pt || ""}`)
      .join(" ")
      .toLocaleLowerCase();
    const lineage = lineageOf(personId);
    // Only for someone the tree does not connect to the subject: how they are said to
    // connect (a family tradition or a hypothesis), shown instead of a relationship.
    const showConnection = personId !== SUBJECT_ID && !lineage;

    peopleView[personId] = {
      ...identity,
      biography: buildBiography(personId),
      lineage,
      connection: showConnection ? trimmedText(person.connection) : null,
      connectionPt: showConnection ? trimmedText(person.connection_pt) : null,
      nationality,
      nameVariants: (person.name_variants || [])
        .map((variant) => variant?.value)
        .filter((value) => typeof value === "string"),
      events: [...personEvents[personId]].sort((a, b) =>
        `${a.type}${JSON.stringify(a.date)}`.localeCompare(`${b.type}${JSON.stringify(b.date)}`),
      ),
      sourceCount: sourceIds.length,
      sources: sourceIds
        .filter((id) => sourceView[id])
        .map((id) => ({ ...sourceView[id], group: groupOf(rank.get(id)) })),
      spouses: spousesByPerson[personId].map((entry) => ({
        id: entry.spouseId,
        name: people[entry.spouseId]?.preferred_name || entry.spouseId,
        marriage: marriageByFamily[entry.familyId] || null,
      })),
      occupations: (person.occupations || [])
        .filter((occupation) => occupation && typeof occupation.value === "string" && occupation.value.trim())
        .map((occupation) => ({
          value: occupation.value.trim(),
          note: trimmedText(occupation.note),
          sourceIds: stringIds(occupation.source_ids),
        })),
      notes,
      profile: trimmedText(person.profile),
      profilePt: trimmedText(person.profile_pt),
      siblings: siblingsByPerson[personId],
      children: childrenByPerson[personId],
      fanReferences: (fanByPerson[personId] || []).slice().sort((a, b) => a.id.localeCompare(b.id)),
      hasConflict: conflictTerms.some((term) => conflictText.includes(term)),
    };
  }

  return {
    people: peopleView,
    parentsByChild,
    marriageByFamily,
    sources: sourceView,
    fan: fanView,
    familyCount: Object.keys(families).length,
  };
}
