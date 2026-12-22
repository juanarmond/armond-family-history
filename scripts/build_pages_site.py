"""Build the privacy-filtered static site for GitHub Pages.

Design goal: stay in step with the viewer automatically. Rather than hardcoding
which viewer files to copy or which person fields to publish (both of which drift
as the viewer grows), this script:

* copies the entire ``family-tree-viewer/`` directory (so every JS module, incl.
  ``i18n.js`` and any future file, plus ``vendor/``, ships automatically); and
* publishes deceased people *verbatim* (so new person fields such as
  ``nationality``/``sex``/``occupations`` appear without edits here), while
  reducing only the entity kinds that carry private evidence text.

Privacy model (the site and the repository are both public; records naming living
people are held privately outside the repository — owner decision, 2026-10-11):

* people    – deceased verbatim; living reduced to a private stub (structural
              family links only, name and all attributes withheld). Fail closed:
              anyone whose ``privacy`` is not ``deceased`` counts as living.
* events    – dropped when any participant is living; otherwise verbatim.
* families  – verbatim, except that a family whose partners include a living person
              loses its notes.
* places    – verbatim.
* sources   – a record about only deceased people is published verbatim, and its
              evidence scan is deployed (owner directive: the dead may be shown).
              A record involving any living person (the owner's own documents), or
              marked ``withhold_from_site: true`` because its scan names a living person
              who is not modelled, or ``held_privately: true``, is reduced to display
              metadata, with no scan, transcription or link.
* fan       – same rule; all are third-party (deceased) records, so published with
              their scans unless one ever names a living participant.
* everywhere – living people's full names are scrubbed from every published record
              (the knowledge base applies the same scrubber).

Scans under ``private/`` (the private store) are never copied: only ``evidence/``
paths of publishable records are.

Only the scans of publishable (deceased-only) records are copied into the site,
under their repository-relative evidence/ path. Sources are written into their
category subfolders to match the viewer's per-category fetch paths. A JPEG longer
than SCAN_MAX_SIDE on its long side is published as a reduced copy under the same
path, so the site stays under GitHub Pages' 1 GB limit; the repository keeps the
original bytes, and the build fails if the site would still exceed the limit.

A multi-page PDF is also rendered into page images, because iOS draws only the first
page of a PDF embedded in a page. A short PDF shows every page; a book or thesis lists
the pages to show in ``show_pages`` (the cover, then the cited pages). The published
record's file reference gains a site-only ``rendered_pages`` list that the viewer reads.
"""

from __future__ import annotations

import copy
import hashlib
import json
import shutil
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageOps
import yaml

from build_knowledge_base import (
    build as build_knowledge_base,
    involves_living,
    links_living,
    living_name_scrubber,
    load_kinds,
    source_is_public,
)
from validation.model import SAFE_DUMPER, evidence_file_records, is_withheld, living_ids

ROOT = Path.cwd()
VIEWER = ROOT / "family-tree-viewer"
DATA = ROOT / "data"
OUTPUT = ROOT / "_site"

# Non-private display metadata kept on public sources / fan references. The
# viewer degrades gracefully when the omitted (private) fields are absent.
PUBLIC_SOURCE_FIELDS = (
    "schema_version",
    "id",
    "title",
    "record_type",
    "record_category",
    "source_form",
    "information_quality",
    "event_date",
    "private",
)
PUBLIC_FAN_FIELDS = (
    "schema_version",
    "id",
    "title",
    "record_type",
    "record_category",
    "event_date",
    "event_place_text",
)


def source_subpaths() -> dict[str, str]:
    """Map each source id to its category subfolder under ``data/sources``.

    Mirrors the on-disk layout, which the viewer fetches by category, so a new
    source category ships correctly without editing this script. The validator
    enforces that a file is named after its id.
    """
    sources_root = DATA / "sources"
    return {
        path.stem: path.parent.relative_to(sources_root).as_posix()
        for path in sources_root.rglob("*.yaml")
    }


def scan_paths(record: dict) -> list[str]:
    """Every evidence image the record ships: the primary scan PLUS each continuation
    page. Omitting additional_pages leaves multi-page documents broken in the deployed
    viewer — only page 1 (digital_file) would resolve."""
    return [
        ref["path"]
        for ref in evidence_file_records(record)
        if isinstance(ref.get("path"), str) and ref["path"].startswith("evidence/")
    ]


def reduce_record(record: dict, fields: tuple[str, ...]) -> dict:
    out = {key: record[key] for key in fields if key in record}
    out.setdefault("schema_version", record.get("schema_version", 1))
    out.setdefault("id", record["id"])
    return out


# A PDF longer than this must list its pages in show_pages: a whole book would otherwise
# ship hundreds of page images.
MAX_PAGES_WITHOUT_LIST = 40
# Rendered width in pixels: printed text stays legible when a phone enlarges the page.
PAGE_WIDTH = 1400
# Published scans: a JPEG longer than this on its long side is published as a reduced
# copy under the same path. Handwriting stays legible on a phone or a laptop, and the
# largest archive scans (about 3000 × 4200 px) no longer push the site past GitHub
# Pages' 1 GB limit. The repository keeps the archive's bytes unchanged.
SCAN_MAX_SIDE = 2400
SCAN_QUALITY = 80
# Reduced copies, keyed by the original's SHA-256, so a rebuild (and `make check`,
# which builds the site) does not redo them. Gitignored.
SCAN_CACHE = ".pages-scan-cache"
# GitHub Pages refuses a published site larger than 1 GB: fail the build instead.
SITE_LIMIT_BYTES = 1_000_000_000


def without_padding(data: bytes) -> bytes | None:
    """The JPEG cut at its last end-of-image marker when only zero bytes follow it, else None."""
    end = data.rfind(b"\xff\xd9") + 2
    tail = data[end:]
    return data[:end] if end > 1 and tail and not tail.strip(b"\0") else None


def published_scan(rel: str) -> Path:
    """The file to publish for one evidence scan: the scan itself, or a reduced copy of it.

    Only a readable JPEG whose long side exceeds SCAN_MAX_SIDE is reduced, and only when
    the reduced copy is smaller. A smaller JPEG padded with zero bytes after its end marker
    (as some archive downloads are) is published without the padding; anything else is
    published byte for byte.
    """
    src = ROOT / rel
    if src.suffix.lower() not in (".jpg", ".jpeg"):
        return src
    data = src.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    stem = ROOT / SCAN_CACHE / f"{digest}-{SCAN_MAX_SIDE}-q{SCAN_QUALITY}"
    reduced, keep = stem.with_suffix(".jpg"), stem.with_suffix(".keep")
    if reduced.exists():
        return reduced
    if keep.exists() and without_padding(data) is None:
        return src
    stem.parent.mkdir(parents=True, exist_ok=True)
    partial = stem.with_suffix(".partial")
    try:
        with Image.open(src) as image:
            if max(image.size) <= SCAN_MAX_SIDE:
                trimmed = without_padding(data)
                if trimmed is None:
                    keep.touch()
                    return src
                partial.write_bytes(trimmed)
                partial.replace(reduced)
                return reduced
            icc = image.info.get("icc_profile")
            small = ImageOps.exif_transpose(image)
            if small.mode not in ("RGB", "L"):
                small = small.convert("RGB")
            small.thumbnail((SCAN_MAX_SIDE, SCAN_MAX_SIDE), Image.LANCZOS)
            small.save(partial, "JPEG", quality=SCAN_QUALITY, optimize=True, progressive=True,
                       **({"icc_profile": icc} if icc else {}))
    except OSError:  # not a readable image: publish it as it is
        partial.unlink(missing_ok=True)
        keep.touch()
        return src
    if partial.stat().st_size >= src.stat().st_size:
        partial.unlink()
        keep.touch()
        return src
    partial.replace(reduced)
    return reduced


def render_tiff(path: str) -> list[dict]:
    """A browser-displayable JPEG of a TIFF scan, written beside it in the site.

    Most browsers cannot draw a TIFF; the evidence keeps the archive's bytes unchanged
    (evidence/README.md), so the site shows this rendering and still links the TIFF.
    """
    with Image.open(ROOT / path) as image:
        rendered = image.convert("RGB")
    rendered.thumbnail((SCAN_MAX_SIDE, SCAN_MAX_SIDE), Image.LANCZOS)
    rel = f"{path.rsplit('.', 1)[0]}-display.jpg"
    (OUTPUT / rel).parent.mkdir(parents=True, exist_ok=True)
    rendered.save(OUTPUT / rel, "JPEG", quality=85, optimize=True, progressive=True)
    return [{"path": rel, "page": 1}]


def render_pdf(record_id: str, path: str, ref: dict) -> list[dict]:
    """JPEGs of a multi-page PDF's pages (or of its ``show_pages``), written beside it in the site."""
    pdf = pdfium.PdfDocument(ROOT / path)
    try:
        total = len(pdf)
        wanted = ref.get("show_pages") or (
            [{"page": number} for number in range(1, total + 1)] if total > 1 else []
        )
        if total > MAX_PAGES_WITHOUT_LIST and not ref.get("show_pages"):
            raise SystemExit(f"{record_id}: {path} has {total} pages; list the pages to show in show_pages")
        rendered = []
        for spec in wanted:
            number = spec["page"]
            if number > total:
                raise SystemExit(f"{record_id}: show_pages asks for page {number} of a {total}-page PDF")
            page = pdf[number - 1]
            image = page.render(scale=PAGE_WIDTH / page.get_width()).to_pil().convert("RGB")
            rel = f"{path[:-4]}-page-{number:04d}.jpg"
            (OUTPUT / rel).parent.mkdir(parents=True, exist_ok=True)
            # Progressive: a slow connection shows the whole page at once, then sharpens it.
            image.save(OUTPUT / rel, "JPEG", quality=80, optimize=True, progressive=True)
            rendered.append({"path": rel, "page": number, **{k: spec[k] for k in ("label", "label_pt") if k in spec}})
    finally:
        pdf.close()
    return rendered


def render_pdf_pages(record: dict) -> tuple[dict, int]:
    """Return the record with its multi-page PDFs and its TIFFs rendered, and how many images were drawn.

    Each such file reference gains ``rendered_pages`` — ``{path, page, label?, label_pt?}``
    for every image written beside the file in the site. The record itself is not changed.
    """
    refs = [("digital_file", None), *(("additional_pages", i) for i in range(len(record.get("additional_pages") or [])))]
    out = record
    drawn = 0
    for key, index in refs:
        ref = record.get(key) if index is None else record[key][index]
        path = ref.get("path") if isinstance(ref, dict) else None
        if not isinstance(path, str) or not (ROOT / path).is_file():
            continue
        if path.lower().endswith((".tif", ".tiff")):
            rendered = render_tiff(path)
        elif path.lower().endswith(".pdf"):
            rendered = render_pdf(record["id"], path, ref)
        else:
            continue
        if rendered:
            if out is record:
                out = copy.deepcopy(record)
            (out[key] if index is None else out[key][index])["rendered_pages"] = rendered
            drawn += len(rendered)
    return out, drawn


def main() -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)

    # Dynamic file copy: ship the whole viewer directory. The committed
    # entity-index.json is regenerated below; package.json/README.md are inert.
    shutil.copytree(VIEWER, OUTPUT)

    loader = OUTPUT / "data-loader.js"
    loader.write_text(
        loader.read_text(encoding="utf-8")
        .replace('const DATA_ROOT = "../data";', 'const DATA_ROOT = "./data";')
        .replace('const EVIDENCE_ROOT = "..";', 'const EVIDENCE_ROOT = ".";')
        .replace("const DATA_BUNDLE = null;", 'const DATA_BUNDLE = "./data/bundle.json";'),
        encoding="utf-8",
    )
    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")

    loaded = load_kinds(DATA, ("people", "families", "events", "places", "sources", "fan"))
    people = loaded["people"]
    families = loaded["families"]
    events = loaded["events"]
    places = loaded["places"]
    sources = loaded["sources"]
    fan = loaded["fan"]

    # Fail closed: anyone not explicitly deceased ("living", "unknown" or unset) is
    # treated as living.
    living = living_ids(people)

    # People: deceased verbatim; living reduced to a structural stub.
    public_people: dict[str, dict] = {}
    for pid, person in people.items():
        if pid in living:
            public_people[pid] = {
                "schema_version": person.get("schema_version", 1),
                "id": pid,
                "preferred_name": "Private living person",
                "privacy": person.get("privacy", "living"),
                "family_ids": person.get("family_ids", []),
            }
        else:
            public_people[pid] = person

    # Events: drop any that involve a living participant.
    public_events = {
        eid: event
        for eid, event in events.items()
        if not involves_living(event.get("participants"), living)
    }

    # Evidence scans to publish (repository-relative paths). Only the scans of
    # deceased-only records are deployed; living people's own documents are withheld.
    evidence_to_copy: set[str] = set()
    rendered_pages = 0

    def publish(record: dict) -> dict:
        """A publishable record verbatim, its PDFs and TIFFs rendered and its scans queued."""
        nonlocal rendered_pages
        published, drawn = render_pdf_pages(record)
        rendered_pages += drawn
        evidence_to_copy.update(scan_paths(record))
        return published

    # Sources: a record about only deceased people is published verbatim (its scan
    # and transcription included); a record involving any living person (the owner's
    # own documents) is reduced to display metadata, with no scan or transcription.
    public_sources: dict[str, dict] = {}
    for sid, source in sources.items():
        if source_is_public(source, living):
            public_sources[sid] = publish(source)
            continue
        reduced = reduce_record(source, PUBLIC_SOURCE_FIELDS)
        if links_living(source, living):
            reduced.pop("event_date", None)  # a living person's own date stays private
        reduced["linked_people"] = [
            pid for pid in source.get("linked_people", []) if pid not in living
        ]
        public_sources[sid] = reduced

    # FAN references: same rule. All are third-party (deceased) records, so they are
    # published verbatim with their scans unless one ever names a living participant.
    public_fan: dict[str, dict] = {}
    for fid, ref in fan.items():
        if not involves_living(ref.get("participants"), living) and not is_withheld(ref):
            public_fan[fid] = publish(ref)
            continue
        reduced = reduce_record(ref, PUBLIC_FAN_FIELDS)
        reduced["participants"] = [
            {k: v for k, v in item.items() if k in ("person_id", "role", "note")}
            for item in ref.get("participants", [])
            if isinstance(item, dict) and item.get("person_id") not in living
        ]
        public_fan[fid] = reduced

    # Families: structural and verbatim, except that a family whose partners include a
    # living person loses its notes — they describe the living couple.
    public_families: dict[str, dict] = {}
    for fid, family in families.items():
        if involves_living(family.get("partners"), living):
            family = {key: value for key, value in family.items() if key != "notes"}
        public_families[fid] = family

    scrub = living_name_scrubber(people)
    datasets = {
        "people": public_people,
        "families": public_families,
        "events": public_events,
        "places": places,
        "sources": public_sources,
        "fan": public_fan,
    }

    source_dirs = source_subpaths()
    # Every published entity again in one file, so the viewer loads the archive in one request
    # instead of one per entity. json.dumps has no fallback, so a value YAML would not round-trip
    # as JSON (an unquoted date) fails the build rather than reaching the viewer changed.
    bundle: dict[str, dict[str, dict]] = {}
    for kind, entities in datasets.items():
        bundle[kind] = {}
        for entity_id, entity in sorted(entities.items()):
            published = bundle[kind][entity_id] = scrub(entity)
            if kind == "sources":
                sub = source_dirs.get(entity_id)
                if not sub:
                    raise SystemExit(f"No category folder for source {entity_id}")
                target = OUTPUT / "data" / "sources" / sub
            else:
                target = OUTPUT / "data" / kind
            target.mkdir(parents=True, exist_ok=True)
            (target / f"{entity_id}.yaml").write_text(
                yaml.dump(published, Dumper=SAFE_DUMPER, allow_unicode=True, sort_keys=False, width=100),
                encoding="utf-8",
            )
    (OUTPUT / "data" / "bundle.json").write_text(
        json.dumps(bundle, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )

    entity_index = {kind: list(entities) for kind, entities in bundle.items()}  # ids, sorted above
    (OUTPUT / "entity-index.json").write_text(
        json.dumps(entity_index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # Regenerate the AI-assistant knowledge base fresh into the deployed site, so the
    # family-assistant Worker always fetches current data. It applies the same
    # living-person privacy rules as this build to the raw entities loaded above. The
    # committed viewer dir's kb/ is gitignored, so any stale local copy copied above is
    # overwritten here.
    kb_out = OUTPUT / "kb"
    if kb_out.exists():
        shutil.rmtree(kb_out)
    kb_stats = build_knowledge_base(DATA, kb_out, loaded)

    # Deploy the evidence scans for the publishable (deceased-only) records,
    # preserving their repository-relative paths so evidenceHref resolves.
    copied = 0
    for rel in sorted(evidence_to_copy):
        src = ROOT / rel
        if not src.exists():
            continue
        dest = OUTPUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(published_scan(rel), dest)
        copied += 1

    site_bytes = sum(path.stat().st_size for path in OUTPUT.rglob("*") if path.is_file())
    if site_bytes > SITE_LIMIT_BYTES:
        raise SystemExit(
            f"The built site is {site_bytes / 1e9:.2f} GB; GitHub Pages refuses a site over 1 GB."
        )

    print(
        "Built privacy-filtered Pages site:",
        f"{len(public_people)} people,",
        f"{len(families)} families,",
        f"{len(public_events)} events,",
        f"{len(places)} places,",
        f"{len(public_sources)} sources,",
        f"{len(public_fan)} fan,",
        f"{copied} evidence scans,",
        f"{rendered_pages} PDF pages and TIFFs rendered,",
        f"{site_bytes / 1e6:,.0f} MB in all",
    )
    print(
        "  + knowledge base:",
        f"{kb_stats['people']} people, {kb_stats['sources']} sources,",
        f"{kb_stats['names']} names / {kb_stats['tokens']} tokens indexed,",
        f"Tier A ≈ {kb_stats['tier_a_tokens_est']:,} tokens",
    )


if __name__ == "__main__":
    main()
