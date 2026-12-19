// Unit tests for the pure projection logic in family-tree-viewer/data-loader.js.
// Run directly with `node --test tests/js/`, or via tests/test_data_loader_js.py
// inside `make check`.

import test from "node:test";
import assert from "node:assert/strict";

import { projectTreeData, evidenceHref } from "../../family-tree-viewer/data-loader.js";

function fixtures() {
  const people = {
    "P-1": {
      id: "P-1",
      preferred_name: "Ann Alpha",
      privacy: "deceased",
      nationality: "Brazilian",
      name_variants: [{ value: "Ann Alpha" }, { value: "Anna Alpha" }],
      occupations: [{ value: "lavrador", source_ids: ["S-1"], note: "test note" }],
      profile: "## Identity\nAnn's English portrait.",
      profile_pt: "## Identidade\nRetrato de Ann em português.",
      notes: [
        {
          text: "Possible conflict with the civil record.",
          text_pt: "Possível conflito com o registo civil.",
        },
        { text: "A note with no translation." },
      ],
    },
    "P-2": {
      id: "P-2",
      preferred_name: "Bob Beta",
      privacy: "deceased",
      name_variants: [{ value: "Bob Beta" }],
      notes: [],
    },
    "P-3": {
      id: "P-3",
      preferred_name: "Private living person",
      privacy: "living",
      nationality: "Brazilian",
      name_variants: [{ value: "A Real Living Name" }],
      occupations: [{ value: "secret job", source_ids: ["S-1"] }],
      profile: "Secret living portrait.",
      notes: [{ text: "Sensitive living-person note." }],
      event_ids: ["E-4"],
    },
    "P-4": { id: "P-4", preferred_name: "Cara Gamma", privacy: "deceased" },
    "P-5": { id: "P-5", preferred_name: "Dan Delta", privacy: "deceased" },
  };

  const families = {
    "F-1": {
      id: "F-1",
      partners: [
        { person_id: "P-1", role: "parent" },
        { person_id: "P-2", role: "parent" },
      ],
      children: [
        {
          person_id: "P-4",
          parent_relationships: [
            { parent_id: "P-1", relationship_type: "unknown", status: "confirmed", source_ids: ["S-1"] },
            { parent_id: "P-2", relationship_type: "unknown", status: "hypothesis", source_ids: ["S-1"] },
          ],
        },
        { person_id: "P-5" },
        { person_id: "P-3" },
      ],
      documented_children: [
        { name: "Baby Delta", source_ids: ["S-1"], lifespan: "1878–1879", note: "died young" },
      ],
    },
  };

  const events = {
    "E-1": {
      id: "E-1",
      event_type: "marriage",
      date: { kind: "exact", value: "1900-05-01" },
      place_id: "PL-1",
      participants: [
        { person_id: "P-1", role: "spouse" },
        { person_id: "P-2", role: "spouse" },
      ],
      status: "strong-evidence",
      source_ids: ["S-1"],
    },
    "E-2": {
      id: "E-2",
      event_type: "birth",
      date: { kind: "year", year: 1875 },
      place_id: "PL-1",
      participants: [{ person_id: "P-4", role: "principal" }],
      status: "confirmed",
      source_ids: ["S-2"],
    },
    "E-3": {
      id: "E-3",
      event_type: "death",
      date: { kind: "year", year: 1950 },
      participants: [
        { person_id: "P-4", role: "principal" },
        { person_id: "P-1", role: "parent" },
      ],
      status: "confirmed",
      source_ids: ["S-2"],
    },
    "E-4": {
      id: "E-4",
      event_type: "birth",
      date: { kind: "year", year: 1990 },
      participants: [{ person_id: "P-3", role: "principal" }],
      status: "confirmed",
      source_ids: [],
    },
  };

  const places = { "PL-1": { id: "PL-1", preferred_name: "Rio de Janeiro, Brazil" } };

  const sources = {
    "S-1": {
      id: "S-1",
      title: "Civil marriage record",
      record_type: "Civil marriage register entry",
      source_form: "original",
      information_quality: "primary",
      reliability: { limitations: "The ink is faded in places." },
      transcription: "Marriage entry text.",
      transcription_pt: "Texto do assento de casamento.",
      abstract: "A civil marriage.",
      abstract_pt: "Um casamento civil.",
      repository: { url: "https://example.org/s1", repository_path: "evidence/civil/S-1.jpg" },
      digital_file: { path: "evidence/civil/S-1.jpg" },
      private: true,
      linked_people: ["P-1", "P-2", "P-4"],
    },
    "S-2": {
      id: "S-2",
      title: "Owner-supplied recollection",
      record_type: "Family recollection",
      repository: { repository_path: "STATUS.md" },
      private: true,
      linked_people: ["P-4"],
    },
  };

  const fan = {
    "FAN-1": {
      id: "FAN-1",
      title: "1900 deed witnessed by Ann",
      record_type: "Escritura",
      record_category: "notarial",
      usage: "context",
      event_date: { kind: "year", year: 1900 },
      event_place_text: "Muriaé, Minas Gerais, Brazil",
      transcription: "… Ann Alpha, testemunha …",
      abstract: "A deed Ann witnessed.",
      repository: { url: "https://example.org/fan1" },
      digital_file: { path: "evidence/references/FAN-1.jpg" },
      participants: [{ person_id: "P-1", role: "testemunha", note: "witness" }],
    },
    "FAN-2": {
      id: "FAN-2",
      title: "A living person's context record",
      record_type: "Inventário",
      record_category: "court_or_probate",
      usage: "context",
      digital_file: { path: "evidence/references/FAN-2.jpg" },
      participants: [{ person_id: "P-3", role: "credor" }],
    },
  };

  return { people, families, events, places, sources, fan };
}

test("evidenceHref only exposes files under evidence/", () => {
  assert.equal(evidenceHref("evidence/civil/x.jpg"), "../evidence/civil/x.jpg");
  assert.equal(evidenceHref("evidence/parish/y.pdf"), "../evidence/parish/y.pdf");
  assert.equal(evidenceHref("STATUS.md"), null, "internal docs must not become file links");
  assert.equal(evidenceHref(null), null);
  assert.equal(evidenceHref(""), null);
});

test("parent relationships are grouped by child with status and family", () => {
  const data = projectTreeData(fixtures());
  const parents = data.parentsByChild["P-4"];
  assert.equal(parents.length, 2);
  const byId = Object.fromEntries(parents.map((p) => [p.parentId, p]));
  assert.equal(byId["P-1"].status, "confirmed");
  assert.equal(byId["P-2"].status, "hypothesis");
  assert.equal(byId["P-1"].familyId, "F-1");
});

test("a marriage event is matched to its family by spouse participants", () => {
  const data = projectTreeData(fixtures());
  const marriage = data.marriageByFamily["F-1"];
  assert.ok(marriage, "F-1 should have a matched marriage");
  assert.equal(marriage.date.value, "1900-05-01");
  assert.equal(marriage.place, "Rio de Janeiro, Brazil");
  assert.equal(marriage.status, "strong-evidence");
});

test("spouses are paired both ways with their marriage", () => {
  const data = projectTreeData(fixtures());
  const spouses = data.people["P-1"].spouses;
  assert.equal(spouses.length, 1);
  assert.equal(spouses[0].id, "P-2");
  assert.equal(spouses[0].name, "Bob Beta");
  assert.equal(spouses[0].marriage.date.value, "1900-05-01");
  assert.equal(data.people["P-2"].spouses[0].id, "P-1");
});

test("conflict is detected from notes and variants", () => {
  const data = projectTreeData(fixtures());
  assert.equal(data.people["P-1"].hasConflict, true);
  assert.equal(data.people["P-2"].hasConflict, false);
});

test("occupations are projected for the deceased and stripped for the living", () => {
  const data = projectTreeData(fixtures());
  const occ = data.people["P-1"].occupations;
  assert.equal(occ.length, 1);
  assert.equal(occ[0].value, "lavrador");
  assert.equal(occ[0].note, "test note");
  assert.deepEqual(occ[0].sourceIds, ["S-1"]);
  assert.deepEqual(data.people["P-3"].occupations, []);
});

test("source view gates files and carries citation metadata", () => {
  const data = projectTreeData(fixtures());
  const s1 = data.sources["S-1"];
  assert.equal(s1.file, "../evidence/civil/S-1.jpg");
  assert.equal(s1.url, "https://example.org/s1");
  assert.equal(s1.sourceForm, "original");
  assert.equal(s1.quality, "primary");
  assert.equal(s1.limitation, "The ink is faded in places.");
  assert.deepEqual(s1.linkedPeople, ["P-1", "P-2", "P-4"], "the people a record is about, for filing it under a branch");

  const s2 = data.sources["S-2"];
  assert.equal(s2.file, null, "a repository_path of STATUS.md must not become a file link");
  assert.equal(s2.url, null);
});

test("a deceased person aggregates sources from links, events and relationships", () => {
  const data = projectTreeData(fixtures());
  const p4 = data.people["P-4"];
  assert.equal(p4.sourceCount, 2, "P-4 should gather S-1 (link/relationship) and S-2 (event)");
  const ids = p4.sources.map((s) => s.id).sort();
  assert.deepEqual(ids, ["S-1", "S-2"]);
});

test("an event lands only on its subject, not on people it merely references", () => {
  const data = projectTreeData(fixtures());
  // P-1 is only a "parent" in P-4's death (E-3), so E-3 must not be on P-1's timeline.
  assert.deepEqual(
    data.people["P-1"].events.map((e) => e.type).sort(),
    ["marriage"],
  );
  // P-4 is the principal of both its birth (E-2) and death (E-3).
  assert.deepEqual(
    data.people["P-4"].events.map((e) => e.type).sort(),
    ["birth", "death"],
  );
});

test("living people are minimised", () => {
  const data = projectTreeData(fixtures());
  const p3 = data.people["P-3"];
  assert.deepEqual(p3.nameVariants, []);
  assert.deepEqual(p3.sources, []);
  assert.deepEqual(p3.spouses, []);
  assert.deepEqual(p3.notes, []);
  assert.deepEqual(p3.occupations, []);
  assert.deepEqual(p3.fanReferences, []);
  assert.deepEqual(p3.siblings, []);
  assert.deepEqual(p3.children, []);
  assert.deepEqual(p3.events, [], "a living person's own events (birth/death PII) are redacted");
});

test("children include modelled deceased and documented children of a person's unions, omitting the living", () => {
  const data = projectTreeData(fixtures());
  const kids = data.people["P-1"].children;
  const persons = kids.filter((s) => s.type === "person").map((s) => s.id).sort();
  assert.deepEqual(persons, ["P-4", "P-5"], "deceased modelled children appear; the living P-3 is omitted");
  const documented = kids.filter((s) => s.type === "documented");
  assert.equal(documented.length, 1);
  assert.equal(documented[0].name, "Baby Delta");
  // P-2 is the other partner of F-1 and shares the same children.
  const p2 = data.people["P-2"].children.filter((s) => s.type === "person").map((s) => s.id).sort();
  assert.deepEqual(p2, ["P-4", "P-5"]);
});

test("siblings include modelled deceased and documented children, omitting the living", () => {
  const data = projectTreeData(fixtures());
  const sibs = data.people["P-4"].siblings;
  const persons = sibs.filter((s) => s.type === "person").map((s) => s.id);
  assert.ok(persons.includes("P-5"), "a deceased modelled sibling appears");
  assert.ok(!persons.includes("P-3"), "a possibly-living modelled sibling is omitted");
  const documented = sibs.filter((s) => s.type === "documented");
  assert.equal(documented.length, 1);
  assert.equal(documented[0].name, "Baby Delta");
  assert.equal(documented[0].lifespan, "1878–1879");
  assert.deepEqual(documented[0].sourceIds, ["S-1"]);
});

test("FAN references are projected per person with role, place and transcription", () => {
  const data = projectTreeData(fixtures());
  const refs = data.people["P-1"].fanReferences;
  assert.equal(refs.length, 1);
  assert.equal(refs[0].id, "FAN-1");
  assert.equal(refs[0].role, "testemunha");
  assert.equal(refs[0].recordCategory, "notarial");
  assert.equal(refs[0].place, "Muriaé, Minas Gerais, Brazil");
  assert.equal(refs[0].transcription, "… Ann Alpha, testemunha …");
  assert.equal(refs[0].file, "../evidence/references/FAN-1.jpg");
  assert.equal(data.people["P-2"].fanReferences.length, 0);
});

test("nationality is projected, defaults to null, and is kept for the living", () => {
  const data = projectTreeData(fixtures());
  assert.equal(data.people["P-1"].nationality, "Brazilian");
  assert.equal(data.people["P-4"].nationality, null, "absent nationality projects as null");
  assert.equal(
    data.people["P-3"].nationality,
    "Brazilian",
    "nationality is low-sensitivity and is not redacted for living people",
  );
});

test("source view carries transcription and abstract", () => {
  const data = projectTreeData(fixtures());
  assert.equal(data.sources["S-1"].transcription, "Marriage entry text.");
  assert.equal(data.sources["S-1"].abstract, "A civil marriage.");
  assert.equal(data.sources["S-2"].transcription, null);
});

test("source view carries Portuguese translations of transcription and abstract", () => {
  const data = projectTreeData(fixtures());
  assert.equal(data.sources["S-1"].transcriptionPt, "Texto do assento de casamento.");
  assert.equal(data.sources["S-1"].abstractPt, "Um casamento civil.");
  // A source with no Portuguese translation projects null (viewer falls back to EN).
  assert.equal(data.sources["S-2"].transcriptionPt, null);
  assert.equal(data.sources["S-2"].abstractPt, null);
});

test("research notes project as bilingual { en, pt } pairs", () => {
  const data = projectTreeData(fixtures());
  assert.deepEqual(data.people["P-1"].notes, [
    {
      en: "Possible conflict with the civil record.",
      pt: "Possível conflito com o registo civil.",
    },
    { en: "A note with no translation.", pt: null },
  ]);
});

test("the per-person profile (Portrait) projects with its Portuguese variant, gated for the living", () => {
  const data = projectTreeData(fixtures());
  assert.equal(data.people["P-1"].profile, "## Identity\nAnn's English portrait.");
  assert.equal(data.people["P-1"].profilePt, "## Identidade\nRetrato de Ann em português.");
  // A deceased person without a profile projects null (not undefined).
  assert.equal(data.people["P-2"].profile, null);
  assert.equal(data.people["P-2"].profilePt, null);
  // Living people are minimised — no profile leaks even if the source file has one.
  assert.equal(data.people["P-3"].profile, null);
  assert.equal(data.people["P-3"].profilePt, null);
});

test("source view carries a file type for image vs pdf", () => {
  const input = {
    people: {},
    families: {},
    events: {},
    places: {},
    sources: {
      "CIV-1": { title: "img", linked_people: ["P-1"], digital_file: { path: "evidence/civil/x.jpg" } },
      "CIV-2": { title: "pdf", linked_people: ["P-1"], digital_file: { path: "evidence/civil/y.pdf" } },
    },
    fan: {},
  };
  const data = projectTreeData(input);
  assert.equal(data.sources["CIV-1"].fileType, "image");
  assert.equal(data.sources["CIV-2"].fileType, "pdf");
});

test("a rendered PDF becomes its page images, in order, with captions; an unrendered one stays a PDF", () => {
  const book = {
    path: "evidence/publications/PUB-1-book.pdf",
    rendered_pages: [
      { path: "evidence/publications/PUB-1-book-page-0001.jpg", page: 1, label: "Cover", label_pt: "Capa" },
      { path: "evidence/publications/PUB-1-book-page-0305.jpg", page: 305, label: "p. 312" },
    ],
  };
  const input = {
    people: {},
    families: {},
    events: {},
    places: {},
    sources: {
      "PUB-1": { title: "book", linked_people: ["P-1"], digital_file: book },
      "PUB-2": { title: "local", linked_people: ["P-1"], digital_file: { path: "evidence/publications/PUB-2-book.pdf" } },
    },
    fan: {},
  };
  const data = projectTreeData(input);
  assert.deepEqual(data.sources["PUB-1"].pages, [
    { url: "../evidence/publications/PUB-1-book-page-0001.jpg", fileType: "image", label: "Cover", labelPt: "Capa" },
    { url: "../evidence/publications/PUB-1-book-page-0305.jpg", fileType: "image", label: "p. 312", labelPt: null },
  ]);
  assert.equal(data.sources["PUB-1"].fileType, "pdf", "the download link still offers the whole PDF");
  assert.deepEqual(data.sources["PUB-2"].pages, [{ url: "../evidence/publications/PUB-2-book.pdf", fileType: "pdf" }]);
});

test("a person's sources are ordered by life event, supporting records last", () => {
  const input = {
    people: {
      "P-1": {
        id: "P-1", preferred_name: "Test Person", privacy: "deceased",
        name_variants: [], event_ids: ["E-b", "E-m", "E-d"], family_ids: [], notes: [],
      },
    },
    families: {},
    events: {
      "E-b": { id: "E-b", event_type: "birth", date: { kind: "year", year: 1900 }, participants: [{ person_id: "P-1", role: "principal" }], source_ids: ["CIV-b"], status: "confirmed" },
      "E-m": { id: "E-m", event_type: "marriage", date: { kind: "year", year: 1925 }, participants: [{ person_id: "P-1", role: "principal" }], source_ids: ["CIV-m"], status: "confirmed" },
      "E-d": { id: "E-d", event_type: "death", date: { kind: "year", year: 1970 }, participants: [{ person_id: "P-1", role: "principal" }], source_ids: ["CIV-d"], status: "confirmed" },
    },
    places: {},
    sources: {
      "CIV-d": { title: "death", record_category: "civil_registration", linked_people: ["P-1"] },
      "CIV-m": { title: "marriage", record_category: "civil_registration", linked_people: ["P-1"] },
      "CIV-b": { title: "birth", record_category: "civil_registration", linked_people: ["P-1"] },
      "PUB-1": { title: "thesis", record_category: "published_genealogy", linked_people: ["P-1"] },
    },
    fan: {},
  };
  const data = projectTreeData(input);
  const order = data.people["P-1"].sources.map((s) => s.id);
  assert.deepEqual(order, ["CIV-b", "CIV-m", "CIV-d", "PUB-1"]);
});

test("only a material reading gap (reading_reliability: partial) flags the source; peripheral inline markers do not, and neither flags the person", () => {
  const input = {
    people: {
      "P-1": { id: "P-1", preferred_name: "A", privacy: "deceased", name_variants: [], event_ids: [], family_ids: [], notes: [] },
      "P-2": { id: "P-2", preferred_name: "B", privacy: "deceased", name_variants: [], event_ids: [], family_ids: [], notes: [{ text: "unresolved conflict in birth date" }] },
      "P-3": { id: "P-3", preferred_name: "C", privacy: "deceased", name_variants: [], event_ids: [], family_ids: [], notes: [] },
    },
    families: {},
    events: {},
    places: {},
    sources: {
      // A core fact is unreadable → explicitly recorded as partial → flagged.
      "CIV-1": { title: "x", transcription: "faleceu [illegible] de tal", reading_reliability: "partial", linked_people: ["P-1"] },
      // A peripheral marker only (a witness), reviewed and recorded complete → NOT flagged.
      "CIV-2": { title: "y", transcription: "testemunha [uncertain: Fulano] de tal", reading_reliability: "complete", linked_people: ["P-3"] },
      // No gap markers and no field set → NOT flagged.
      "CIV-3": { title: "z", transcription: "a clean, fully legible reading", linked_people: ["P-3"] },
    },
    fan: {},
  };
  const data = projectTreeData(input);
  // The badge fires only on an explicit material gap.
  assert.equal(data.sources["CIV-1"].uncertain, true);
  // A peripheral inline marker no longer brands the whole record.
  assert.equal(data.sources["CIV-2"].uncertain, false);
  // No markers, no field → clean.
  assert.equal(data.sources["CIV-3"].uncertain, false);
  // A source reading gap does NOT flag hasConflict on the person card —
  // it is a source-quality note, already shown in the detail panel.
  assert.equal(data.people["P-1"].hasConflict, false);
  // An explicit conflict/unresolved note in the person's notes DOES flag hasConflict.
  assert.equal(data.people["P-2"].hasConflict, true);
  // No conflict note and no flagged source → not flagged.
  assert.equal(data.people["P-3"].hasConflict, false);
});

test("biography summarises birth, parents, marriage, children, emigration and death", () => {
  const input = {
    people: {
      "P-1": { id: "P-1", preferred_name: "João Bittencourt", privacy: "deceased", sex: "male", name_variants: [], event_ids: ["E-b", "E-d"], family_ids: ["F-1"], notes: [] },
      "P-2": { id: "P-2", preferred_name: "Manoel Bittencourt", privacy: "deceased", sex: "male", name_variants: [], event_ids: [], family_ids: ["F-0"], notes: [] },
      "P-3": { id: "P-3", preferred_name: "Susana Brandão", privacy: "deceased", sex: "female", name_variants: [], event_ids: ["E-m"], family_ids: ["F-1"], notes: [] },
      "P-4": { id: "P-4", preferred_name: "Deocleciano", privacy: "deceased", sex: "male", name_variants: [], event_ids: [], family_ids: ["F-1"], notes: [] },
    },
    families: {
      "F-0": { id: "F-0", partners: [{ person_id: "P-2", role: "parent" }], children: [{ person_id: "P-1", parent_relationships: [{ parent_id: "P-2", status: "confirmed", source_ids: ["S-1"] }] }] },
      "F-1": {
        id: "F-1",
        partners: [{ person_id: "P-1", role: "spouse" }, { person_id: "P-3", role: "spouse" }],
        partner_relationship: { status: "confirmed", source_ids: ["S-1"] },
        children: [{ person_id: "P-4", parent_relationships: [{ parent_id: "P-1", status: "confirmed", source_ids: ["S-1"] }] }],
        event_ids: ["E-m"],
      },
    },
    events: {
      "E-b": { id: "E-b", event_type: "birth", date: { kind: "approximate", text: "about 1847", earliest: 1847 }, place_text: "Ilha de São Miguel, Açores, Portugal", participants: [{ person_id: "P-1", role: "principal" }], source_ids: ["S-1"], status: "confirmed" },
      "E-d": { id: "E-d", event_type: "death", date: { kind: "exact", value: "1915-09-12" }, place_text: "Carangola, Minas Gerais, Brazil", participants: [{ person_id: "P-1", role: "principal" }], source_ids: ["S-1"], status: "confirmed" },
      "E-m": { id: "E-m", event_type: "marriage", date: { kind: "year", year: 1882 }, place_text: "Sapucaia, Rio de Janeiro, Brazil", participants: [{ person_id: "P-1", role: "spouse" }, { person_id: "P-3", role: "spouse" }], source_ids: ["S-1"], status: "confirmed" },
    },
    places: {},
    sources: { "S-1": { title: "x", linked_people: ["P-1"] } },
    fan: {},
  };
  const data = projectTreeData(input);
  const bio = data.people["P-1"].biography;
  assert.equal(bio.birth.place, "Ilha de São Miguel, Açores, Portugal");
  assert.deepEqual(bio.birth.parents, ["Manoel Bittencourt"]);
  assert.equal(bio.birth.emigratedToBrazil, true); // foreign birth + Brazilian death
  assert.equal(bio.marriages[0].spouse, "Susana Brandão");
  assert.deepEqual(bio.children, ["Deocleciano"]);
  assert.equal(bio.death.place, "Carangola, Minas Gerais, Brazil");
  assert.equal(bio.death.age.years, 68); // 1915 - 1847
  assert.equal(bio.death.age.approx, true); // approximate birth year
  // A person known only through a child is not sparse; it drives the "parent of" lead.
  const manoel = data.people["P-2"].biography;
  assert.equal(manoel.parentsOnly, true);
  assert.deepEqual(manoel.children, ["João Bittencourt"]);
});

test("living people get no biography", () => {
  const input = {
    people: { "P-1": { id: "P-1", preferred_name: "Living Person", privacy: "living", sex: "male", name_variants: [], event_ids: [], family_ids: [], notes: [] } },
    families: {}, events: {}, places: {}, sources: {}, fan: {},
  };
  const data = projectTreeData(input);
  assert.equal(data.people["P-1"].biography, null);
});

test("lineage traces the direct line from the subject (P-0001) to each person", () => {
  const input = {
    people: {
      "P-0001": { id: "P-0001", preferred_name: "Juan", privacy: "living", sex: "male", name_variants: [], event_ids: [], family_ids: ["F-1"], notes: [] },
      "P-2": { id: "P-2", preferred_name: "Luis", privacy: "deceased", sex: "male", name_variants: [], event_ids: [], family_ids: ["F-1", "F-2"], notes: [] },
      "P-3": { id: "P-3", preferred_name: "Cidalia", privacy: "deceased", sex: "female", name_variants: [], event_ids: [], family_ids: ["F-2"], notes: [] },
    },
    families: {
      "F-1": { id: "F-1", partners: [{ person_id: "P-2", role: "parent" }], children: [{ person_id: "P-0001", parent_relationships: [{ parent_id: "P-2", status: "confirmed", source_ids: ["S-1"] }] }] },
      "F-2": { id: "F-2", partners: [{ person_id: "P-3", role: "parent" }], children: [{ person_id: "P-2", parent_relationships: [{ parent_id: "P-3", status: "confirmed", source_ids: ["S-1"] }] }] },
    },
    events: {}, places: {}, sources: { "S-1": { title: "x", linked_people: ["P-2"] } }, fan: {},
  };
  const data = projectTreeData(input);
  const cidalia = data.people["P-3"].lineage;
  assert.deepEqual(cidalia.ids, ["P-0001", "P-2", "P-3"]); // Juan → Luis → Cidalia
  assert.equal(cidalia.relationship.kind, "ancestor");
  assert.equal(cidalia.relationship.degree, 2);
  assert.equal(cidalia.relationship.side, "paternal"); // via Juan's father Luis
  // The subject has no lineage to itself; living people are not given one.
  assert.equal(data.people["P-0001"].lineage, null);
});

test("a rejected parentage edge neither links a person to the subject nor names a parent", () => {
  const input = {
    people: {
      "P-0001": { id: "P-0001", preferred_name: "Subject", privacy: "deceased" },
      "P-0002": { id: "P-0002", preferred_name: "Kept Parent", privacy: "deceased" },
      "P-0009": { id: "P-0009", preferred_name: "Rejected Parent", privacy: "deceased" },
    },
    families: {
      "F-1": {
        id: "F-1",
        partners: [{ person_id: "P-0002", role: "parent" }],
        children: [{ person_id: "P-0001", parent_relationships: [{ parent_id: "P-0002", relationship_type: "biological", status: "confirmed", source_ids: [] }] }],
      },
      "F-2": {
        id: "F-2",
        partners: [{ person_id: "P-0009", role: "parent" }],
        children: [{ person_id: "P-0002", parent_relationships: [{ parent_id: "P-0009", relationship_type: "biological", status: "rejected", source_ids: [] }] }],
      },
    },
    events: {},
    places: {},
    sources: {},
    fan: {},
  };
  const data = projectTreeData(input);
  assert.deepEqual(data.people["P-0002"].lineage.ids, ["P-0001", "P-0002"]);
  assert.equal(data.people["P-0009"].lineage, null, "a rejected edge is not a path to the subject");
  assert.ok(!JSON.stringify(data.people["P-0002"].biography || {}).includes("Rejected Parent"));
  assert.equal(data.people["P-0002"].connection, null, "a connected person shows its relationship, not a connection note");
});

test("a child whose every parent link is rejected is left out of the children and siblings rosters", () => {
  const rel = (parent, status) => ({ parent_id: parent, relationship_type: "biological", status, source_ids: [] });
  const input = {
    people: {
      "P-0010": { id: "P-0010", preferred_name: "Father", privacy: "deceased" },
      "P-0011": { id: "P-0011", preferred_name: "Son", privacy: "deceased" },
      "P-0012": { id: "P-0012", preferred_name: "Son's Wife", privacy: "deceased" },
    },
    families: {
      "F-1": {
        id: "F-1",
        partners: [{ person_id: "P-0010", role: "spouse" }],
        children: [
          { person_id: "P-0011", parent_relationships: [rel("P-0010", "strong-evidence")] },
          { person_id: "P-0012", parent_relationships: [rel("P-0010", "rejected")] },
        ],
      },
    },
    events: {},
    places: {},
    sources: {},
    fan: {},
  };
  const data = projectTreeData(input);
  const ids = (list) => list.filter((s) => s.type === "person").map((s) => s.id);
  assert.deepEqual(ids(data.people["P-0010"].children), ["P-0011"], "the rejected child is not a child");
  assert.deepEqual(ids(data.people["P-0011"].siblings), [], "nor a sibling of the kept child");
});

test("a connection note shows only for someone the tree does not connect", () => {
  const input = {
    people: {
      "P-0001": { id: "P-0001", preferred_name: "Subject", privacy: "deceased", connection: "ignored" },
      "P-0007": { id: "P-0007", preferred_name: "Trunk Ancestor", privacy: "deceased", connection: "Family tradition.", connection_pt: "Tradição de família." },
    },
    families: {}, events: {}, places: {}, sources: {}, fan: {},
  };
  const data = projectTreeData(input);
  assert.equal(data.people["P-0007"].connection, "Family tradition.");
  assert.equal(data.people["P-0007"].connectionPt, "Tradição de família.");
});

test("a widow does not inherit her late spouse's death (own events = principal, or spouse/partner in a marriage)", () => {
  // Reproduces the Geraldo/Cidalia bug: a person named only as `spouse` in their partner's
  // death record must not be shown as having died that year, nor as an event on their own
  // timeline (which made a widow read as having died twice).
  const people = {
    "P-H": { id: "P-H", preferred_name: "Husband", privacy: "deceased", name_variants: [{ value: "Husband" }] },
    "P-W": { id: "P-W", preferred_name: "Widow", privacy: "deceased", name_variants: [{ value: "Widow" }] },
  };
  const families = {
    "F-X": {
      id: "F-X",
      partners: [{ person_id: "P-H", role: "spouse" }, { person_id: "P-W", role: "spouse" }],
      children: [],
    },
  };
  const events = {
    "E-M": {
      id: "E-M", event_type: "marriage", date: { kind: "year", year: 1952 },
      participants: [{ person_id: "P-H", role: "spouse" }, { person_id: "P-W", role: "spouse" }],
      status: "confirmed", source_ids: [],
    },
    "E-D": {
      id: "E-D", event_type: "death", date: { kind: "exact", value: "1991-02-18" },
      participants: [{ person_id: "P-H", role: "principal" }, { person_id: "P-W", role: "spouse" }],
      status: "confirmed", source_ids: ["S-D"],
    },
  };
  const sources = {
    "S-D": { id: "S-D", title: "Husband death record", record_type: "Civil death register entry", source_form: "original", information_quality: "primary" },
  };
  const data = projectTreeData({ people, families, events, places: {}, sources });

  // The husband (principal) owns the 1991 death.
  assert.ok(data.people["P-H"].biography.death, "principal's own death is recorded");
  // The widow must NOT inherit it — not in her biography, and NOT as an event on her own
  // timeline (else she reads as having died twice: once as widow, once for real).
  assert.equal(data.people["P-W"].biography.death, null, "widow does not inherit her spouse's death year");
  assert.equal(
    data.people["P-W"].events.filter((e) => e.type === "death").length,
    0,
    "the spouse's death is not listed among the widow's own events",
  );
  // Her marriage (spouse role in a couple event) IS her own event.
  assert.ok(data.people["P-W"].events.some((e) => e.type === "marriage"), "her marriage is her own event");
  // ...and the death record that names her as the widow is still linked to her as a source.
  assert.ok(data.people["P-W"].sources.some((src) => src.id === "S-D"), "the death record naming the widow stays in her sources");
});

test("pages keep an unnumbered first scan ahead of its '-p2' continuation, and drop unpublished scans", () => {
  const input = {
    people: {},
    families: {},
    events: {},
    places: {},
    sources: {
      "CIV-1": {
        title: "two-page marriage",
        linked_people: ["P-1"],
        digital_file: { path: "evidence/civil/CIV-1-marriage-1899.jpg" },
        additional_pages: [{ path: "evidence/civil/CIV-1-marriage-1899-p2.jpg" }],
      },
      "CIV-2": {
        title: "a privately held scan",
        linked_people: ["P-1"],
        digital_file: { path: "private/evidence/civil/CIV-2.jpg" },
      },
    },
    fan: {},
  };
  const data = projectTreeData(input);
  assert.deepEqual(data.sources["CIV-1"].pages.map((page) => page.url), [
    "../evidence/civil/CIV-1-marriage-1899.jpg",
    "../evidence/civil/CIV-1-marriage-1899-p2.jpg",
  ]);
  assert.deepEqual(data.sources["CIV-2"].pages, [], "a page with no published file is not offered to the reader");
  assert.equal(data.sources["CIV-2"].file, null);
});

test("an unknown date's free text never becomes a year or an age", () => {
  // Reproduces P-0024 ("aged about 0": both texts quote the 1915 registration) and P-0048
  // (a rejected 'b.1806' lead quoted in an unknown birth date).
  const person = (id, eventIds) => ({ id, preferred_name: id, privacy: "deceased", name_variants: [], event_ids: eventIds, family_ids: [], notes: [] });
  const vital = (id, type, personId, date) => ({ id, event_type: type, date, participants: [{ person_id: personId, role: "principal" }], source_ids: [], status: "confirmed" });
  const input = {
    people: {
      "P-A": person("P-A", ["E-A1", "E-A2"]),
      "P-B": person("P-B", ["E-B1", "E-B2", "E-B3"]),
      "P-C": person("P-C", ["E-C1", "E-C2"]),
    },
    families: {},
    events: {
      "E-A1": vital("E-A1", "birth", "P-A", { kind: "unknown", text: "The 1915 registration states only the birthplace." }),
      "E-A2": vital("E-A2", "death", "P-A", { kind: "unknown", text: "Before the 12 October 1915 registration; exact date not stated." }),
      // A birth with no year falls back to the baptism's year — an approximate age.
      "E-B1": vital("E-B1", "birth", "P-B", { kind: "unknown", text: "No age stated; the secondary 'b.1806' is rejected as a lead." }),
      "E-B2": vital("E-B2", "baptism", "P-B", { kind: "exact", value: "1810-03-02" }),
      "E-B3": vital("E-B3", "death", "P-B", { kind: "exact", value: "1870-05-01" }),
      // An approximate birth reads its bounds, not the death year its text quotes.
      "E-C1": vital("E-C1", "birth", "P-C", { kind: "approximate", text: "c.1894 (aged 76 at his 1970 death)", earliest: 1893, latest: 1895 }),
      "E-C2": vital("E-C2", "death", "P-C", { kind: "exact", value: "1970-06-01" }),
    },
    places: {},
    sources: {},
    fan: {},
  };
  const data = projectTreeData(input);
  assert.equal(data.people["P-A"].biography.death.age, null, "no year on either side: no age");
  assert.deepEqual(data.people["P-B"].biography.death.age, { years: 60, approx: true }, "from the baptism year, not 1806");
  assert.deepEqual(data.people["P-C"].biography.death.age, { years: 76, approx: true });
});

test("the side of a line comes from the tree when the living parents' sex is withheld", () => {
  // The public site's stubs: the subject and both parents carry no name and no sex.
  const stub = (id, familyIds) => ({ id, preferred_name: "Private living person", privacy: "living", family_ids: familyIds });
  const dead = (id, name) => ({ id, preferred_name: name, privacy: "deceased", name_variants: [], event_ids: [], family_ids: [], notes: [] });
  const child = (personId, parentIds) => ({
    person_id: personId,
    parent_relationships: parentIds.map((parentId) => ({ parent_id: parentId, status: "confirmed", source_ids: [] })),
  });
  const input = {
    people: {
      "P-0001": stub("P-0001", ["F-0011"]),
      "P-0002": stub("P-0002", ["F-0011", "F-0002"]),
      "P-0003": stub("P-0003", ["F-0011", "F-0004"]),
      "P-0004": dead("P-0004", "Geraldo Paz Armond"),
      "P-0006": dead("P-0006", "Antenor Muniz"),
      "P-0020": dead("P-0020", "Aristão Ferreira Armond"),
    },
    families: {
      "F-0011": { id: "F-0011", partners: [{ person_id: "P-0002", role: "spouse" }, { person_id: "P-0003", role: "spouse" }], children: [child("P-0001", ["P-0002", "P-0003"])] },
      "F-0002": { id: "F-0002", partners: [{ person_id: "P-0004", role: "spouse" }], children: [child("P-0002", ["P-0004"])] },
      "F-0004": { id: "F-0004", partners: [{ person_id: "P-0006", role: "spouse" }], children: [child("P-0003", ["P-0006"])] },
      "F-0003": { id: "F-0003", partners: [{ person_id: "P-0020", role: "spouse" }], children: [child("P-0004", ["P-0020"])] },
    },
    events: {}, places: {}, sources: {}, fan: {},
  };
  const data = projectTreeData(input);
  assert.deepEqual(data.people["P-0004"].lineage.relationship, { kind: "ancestor", degree: 2, side: "paternal" });
  assert.deepEqual(data.people["P-0020"].lineage.relationship, { kind: "ancestor", degree: 3, side: "paternal" });
  assert.deepEqual(data.people["P-0006"].lineage.relationship, { kind: "ancestor", degree: 2, side: "maternal" });
  for (const id of ["P-0002", "P-0003"]) {
    assert.equal(data.people[id].lineage, null, "a living parent gets no lineage");
    assert.equal(data.people[id].sex, "unknown", "nothing about the stub is inferred into its own record");
  }
});
