#!/usr/bin/env python3
"""Export the canonical YAML data model to a GEDCOM file (7.0 or 5.5.1).

This is a **full backup**: everything, no redaction — people, families, events,
every source record (cited or not), living people in full, transcriptions, scan
paths/checksums, ``OBJE`` records referencing every scan (each continuation page
included), and rejected edges (flagged `QUAY 0` or kept as a note, never as plain
fact). The repository is public, so every export is a **local, private
backup** and is never committed (owner decision, 2026-10-11). Where the private
store is present (``private/data/``), its full originals of the privately held
records replace their public citation stubs, so the backup stays complete.

- ``make export`` → the GEDCOM text (`.ged`), which *references* the scans.
- ``make export-bundle`` → a **GEDZIP** (`.gdz`): a single portable ZIP that
  packages the GEDCOM plus the actual scan files (7.0 only).
- ``make export-legacy`` → GEDCOM 5.5.1 for the widest commercial-site import.

Version (``--gedcom-version``): ``7.0`` (default, the current FamilySearch
standard) or ``5.5.1``.
"""

from __future__ import annotations

import argparse
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if __package__:
    from .validation.identifiers import ENTITY_CONFIGS, SOURCE_KINDS
    from .validation.model import load_yaml
else:  # pragma: no cover - exercised only when run as a script
    from validation.identifiers import ENTITY_CONFIGS, SOURCE_KINDS
    from validation.model import load_yaml

MONTHS = ["", "JAN", "FEB", "MAR", "APR", "MAY", "JUN",
          "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

QUAY = {"confirmed": "3", "strong-evidence": "2", "hypothesis": "1", "rejected": "0"}
# Strongest first: a child's CHIL/FAMC link follows its best parent-link status.
STATUS_RANK = ("confirmed", "strong-evidence", "hypothesis", "rejected")
SEX_TAG = {"male": "M", "female": "F", "unknown": "U"}

STATUS_NOTE = {
    "hypothesis": "Unproven hypothesis (not yet confirmed by evidence).",
    "rejected": "REJECTED - disproven; retained for completeness, not an asserted "
                "fact.",
}

# Scan format per file extension: (5.5.1 MULTIMEDIA_FORMAT, 7.0 IANA media type).
MEDIA_FORMS = {
    "jpg": ("jpg", "image/jpeg"),
    "jpeg": ("jpg", "image/jpeg"),
    "png": ("png", "image/png"),
    "tif": ("tif", "image/tiff"),
    "tiff": ("tif", "image/tiff"),
    "pdf": ("pdf", "application/pdf"),
}

# INDI-level event tag per event_type. `marriage` is emitted on the FAM instead.
INDI_EVENT_TAGS = {
    "birth": "BIRT",
    "baptism": "BAPM",
    "death": "DEAT",
    "burial": "BURI",
    "residence": "RESI",
    "immigration": "IMMI",
    "naturalisation": "NATU",
    "occupation": "OCCU",
    "probate": "PROB",
    "other": "EVEN",
}

SUPPORTED_VERSIONS = ("7.0", "5.5.1")
# 5.5.1 lines must stay within 255 octets; 7.0 removed CONC and the length cap.
LINE_WRAP = 200
_YEAR = re.compile(r"\b(\d{4})\b")


def xref(entity_id: str) -> str:
    """Turn a repository ID (``CIV-0022``) into a GEDCOM xref (``CIV0022``)."""
    return entity_id.replace("-", "")


def _clean(value: Any) -> str:
    if value is None:
        return ""
    return " ".join(str(value).split())


def _year_in(text: Any) -> str | None:
    match = _YEAR.search(str(text or ""))
    return match.group(1) if match else None


def split_for_conc(text: str, width: int = LINE_WRAP) -> list[str]:
    """Split a 5.5.1 value into CONC chunks of at most `width` UTF-8 octets.

    Readers trim line ends, so a chunk must neither end nor begin with a space: the
    split point moves back to a position between two non-space characters (5.5.1
    advises splitting CONC values at a non-space), so no space is lost on rejoining.
    """
    chunks: list[str] = []
    while len(text.encode("utf-8")) > width:
        limit, size = 0, 0
        for char in text:
            size += len(char.encode("utf-8"))
            if size > width:
                break
            limit += 1
        cut = limit
        while cut > 1 and (text[cut - 1] == " " or text[cut] == " "):
            cut -= 1
        if cut <= 1:  # nothing but spaces to split at: fall back to a hard cut
            cut = limit
        chunks.append(text[:cut])
        text = text[cut:]
    chunks.append(text)
    return chunks


def format_date(date_obj: Any) -> tuple[str | None, str | None]:
    """Map a `common.date` object to (GEDCOM DATE value, phrase).

    The value is None when the date cannot be expressed as a machine date; the
    phrase carries the human wording for fuzzy kinds (approximate/before/after/
    inferred/range) so 7.0 can attach it via a DATE ``PHRASE`` substructure.
    """
    if not isinstance(date_obj, dict):
        return None, None
    kind = date_obj.get("kind")
    if kind == "exact":
        match = re.match(r"(\d{4})-(\d{2})-(\d{2})$", str(date_obj.get("value", "")))
        if not match:
            return None, None
        year, month, day = match.group(1), int(match.group(2)), int(match.group(3))
        return f"{day:02d} {MONTHS[month]} {year}", None
    if kind == "month":
        return f"{MONTHS[int(date_obj['month'])]} {int(date_obj['year'])}", None
    if kind == "year":
        return f"{int(date_obj['year'])}", None
    if kind == "range":
        return f"BET {date_obj['earliest']} AND {date_obj['latest']}", date_obj.get("text")
    if kind == "approximate":
        year = date_obj.get("earliest") or _year_in(date_obj.get("text"))
        return (f"ABT {year}" if year else None), date_obj.get("text")
    if kind == "before":
        year = date_obj.get("latest") or _year_in(date_obj.get("text"))
        return (f"BEF {year}" if year else None), date_obj.get("text")
    if kind == "after":
        year = date_obj.get("earliest") or _year_in(date_obj.get("text"))
        return (f"AFT {year}" if year else None), date_obj.get("text")
    if kind == "inferred":
        year = _year_in(date_obj.get("text"))
        return (f"EST {year}" if year else None), date_obj.get("text")
    # `conflicting` / `unknown`: no machine date.
    return None, date_obj.get("text")


def format_name(full_name: str) -> tuple[str, str, str]:
    """Return (GEDCOM NAME value, given, surname). Surname = last token."""
    cleaned = _clean(full_name)
    tokens = cleaned.split(" ")
    if len(tokens) == 1:
        return f"{cleaned} //", cleaned, ""
    given, surname = " ".join(tokens[:-1]), tokens[-1]
    return f"{given} /{surname}/", given, surname


def load_entities(data_root: Path) -> dict[str, dict[str, dict]]:
    entities: dict[str, dict[str, dict]] = {}
    for kind, config in ENTITY_CONFIGS.items():
        directory = data_root / config.directory
        store: dict[str, dict] = {}
        if directory.exists():
            for path in sorted(directory.glob("*.yaml")):
                data = load_yaml(path)
                if isinstance(data, dict) and isinstance(data.get("id"), str):
                    store[data["id"]] = data
        entities[kind] = store
    return entities


def load_private_originals(data_root: Path) -> dict[str, dict]:
    """Full originals of the privately held source records, keyed by ID.

    They live in the gitignored private store beside ``data/`` (``private/data/
    sources/<category>/<ID>.yaml``) and exist only on the owner's machine; elsewhere
    this returns nothing and the export uses the public citation stubs.
    """
    store = data_root.parent / "private" / "data" / "sources"
    originals: dict[str, dict] = {}
    if store.is_dir():
        for path in sorted(store.glob("*/*.yaml")):
            data = load_yaml(path)
            if isinstance(data, dict) and isinstance(data.get("id"), str):
                originals[data["id"]] = data
    return originals


class GedcomBuilder:
    def __init__(
        self,
        data_root: Path,
        *,
        version: str = "7.0",
        include_hypotheses: bool = True,
        include_notes: bool = True,
    ) -> None:
        if version not in SUPPORTED_VERSIONS:
            raise ValueError(f"unsupported GEDCOM version: {version!r}")
        entities = load_entities(data_root)
        self.people = entities["people"]
        self.families = entities["families"]
        self.events = entities["events"]
        self.places = entities["places"]
        self.sources: dict[str, dict] = {}
        for kind in SOURCE_KINDS:
            self.sources.update(entities[kind])
        self.sources.update(load_private_originals(data_root))
        self.version = version
        self.include_hypotheses = include_hypotheses
        self.include_notes = include_notes
        # Person ID -> the sources whose linked_people names them, cited on the INDI.
        self.linked_sources: dict[str, list[str]] = {}
        for source_id in sorted(self.sources):
            for person_id in self.sources[source_id].get("linked_people") or []:
                self.linked_sources.setdefault(person_id, []).append(source_id)
        # Spouse set -> marriage event IDs, for marriages a family does not list.
        self.marriages_by_spouses: dict[frozenset[str], list[str]] = {}
        for event_id in sorted(self.events):
            event = self.events[event_id]
            if event.get("event_type") != "marriage":
                continue
            spouses = frozenset(
                p.get("person_id") for p in event.get("participants", [])
                if p.get("role") in ("spouse", "principal") and p.get("person_id")
            )
            if len(spouses) >= 2:
                self.marriages_by_spouses.setdefault(spouses, []).append(event_id)
        # 7.0 OBJE records to emit: (xref, path, media-type, title, sha256).
        self.media: list[tuple[str, str, str, str, str]] = []
        self.lines: list[str] = []

    # -- low-level emission -------------------------------------------------
    def emit(self, level: int, tag: str, value: str | None = None) -> None:
        """Append a line. In 5.5.1 long free text wraps across CONC; 7.0 does not."""
        if value is None:
            self.lines.append(f"{level} {tag}")
            return
        text = ("@" + value) if value.startswith("@") else value  # escape leading @
        if self.version != "5.5.1":
            self.lines.append(f"{level} {tag} {text}".rstrip())
            return
        first, *rest = split_for_conc(text)
        self.lines.append(f"{level} {tag} {first}".rstrip())
        for chunk in rest:
            self.lines.append(f"{level + 1} CONC {chunk}")

    def pointer(self, level: int, tag: str, entity_id: str) -> None:
        self.lines.append(f"{level} {tag} @{xref(entity_id)}@")

    def cite(self, level: int, source_ids: Any, status: str | None = None) -> None:
        for source_id in source_ids or []:
            if source_id not in self.sources:
                continue
            self.pointer(level, "SOUR", source_id)
            if status and status in QUAY:
                self.emit(level + 1, "QUAY", QUAY[status])

    def note(self, level: int, text: Any, source_ids: Any = None) -> None:
        cleaned = _clean(text)
        if not cleaned:
            return
        self.emit(level, "NOTE", cleaned)
        self.cite(level + 1, source_ids)

    def emit_date(self, level: int, date_obj: Any) -> None:
        value, phrase = format_date(date_obj)
        phrase = _clean(phrase) if phrase else ""
        if self.version == "5.5.1":
            if value:
                self.emit(level, "DATE", value)
            elif phrase:
                self.emit(level, "DATE", f"({phrase})")
            return
        # 7.0: a machine date plus an optional PHRASE; a pure phrase → a NOTE.
        if value:
            self.emit(level, "DATE", value)
            if phrase:
                self.emit(level + 1, "PHRASE", phrase)
        elif phrase:
            self.emit(level, "NOTE", f"Date: {phrase}")

    # -- status gating ------------------------------------------------------
    def allowed(self, status: str | None) -> bool:
        # `rejected` edges are included but flagged (§ emit_status_note);
        # `hypothesis` edges are included+flagged unless explicitly excluded.
        if status == "hypothesis" and not self.include_hypotheses:
            return False
        return True

    def emit_status_note(self, level: int, status: str | None) -> None:
        text = STATUS_NOTE.get(status)
        if text:
            self.emit(level, "NOTE", text)

    @staticmethod
    def child_link_status(child: dict) -> str | None:
        """The strongest status among a child's parent links (None when it has none)."""
        statuses = {r.get("status") for r in child.get("parent_relationships", [])}
        return next((status for status in STATUS_RANK if status in statuses), None)

    def child_linked(self, child: dict) -> bool:
        """Whether the child is written as CHIL/FAMC: never when every parent link is
        rejected (a note keeps it instead), nor when the best link is a hypothesis
        and hypotheses are excluded."""
        status = self.child_link_status(child)
        return status != "rejected" and self.allowed(status)

    def resn_privacy(self, level: int) -> None:
        self.emit(level, "RESN", "PRIVACY" if self.version != "5.5.1" else "privacy")

    def name_type(self) -> str:
        return "AKA" if self.version != "5.5.1" else "aka"

    # -- place --------------------------------------------------------------
    def emit_place(self, level: int, place_id: Any, place_text: Any) -> None:
        name = None
        coords = None
        if place_id and place_id in self.places:
            place = self.places[place_id]
            name = place.get("preferred_name")
            coords = place.get("coordinates")
        elif place_text:
            name = place_text
        if not name:
            return
        self.emit(level, "PLAC", name)
        if isinstance(coords, dict) and "latitude" in coords and "longitude" in coords:
            lat, lon = coords["latitude"], coords["longitude"]
            self.emit(level + 1, "MAP")
            self.emit(level + 2, "LATI", f"{'N' if lat >= 0 else 'S'}{abs(lat):.6f}")
            self.emit(level + 2, "LONG", f"{'E' if lon >= 0 else 'W'}{abs(lon):.6f}")

    # -- header / trailer ---------------------------------------------------
    def emit_header(self) -> None:
        stamp = datetime.now(timezone.utc)
        version = stamp.strftime("%Y.%m.%d")
        date_line = f"{stamp.day:02d} {MONTHS[stamp.month]} {stamp.year}"
        self.emit(0, "HEAD")
        self.emit(1, "GEDC")
        self.emit(2, "VERS", self.version)
        if self.version == "5.5.1":
            self.emit(2, "FORM", "LINEAGE-LINKED")
        self.emit(1, "SOUR", "ARMOND-FAMILY-HISTORY")
        self.emit(2, "NAME", "Armond Family History")
        self.emit(2, "VERS", version)
        self.emit(1, "DATE", date_line)
        self.pointer(1, "SUBM", "SUBM-0001")
        if self.version == "5.5.1":
            self.emit(1, "CHAR", "UTF-8")
            self.emit(1, "LANG", "Portuguese")
        else:
            self.emit(1, "LANG", "pt-BR")
        self.lines.append("0 @SUBM0001@ SUBM")
        self.emit(1, "NAME", "Armond Family History")

    # -- individuals --------------------------------------------------------
    def emit_person(self, person_id: str) -> None:
        person = self.people[person_id]
        self.lines.append(f"0 @{xref(person_id)}@ INDI")

        name_value, given, surname = format_name(person.get("preferred_name", ""))
        self.emit(1, "NAME", name_value)
        if given:
            self.emit(2, "GIVN", given)
        if surname:
            self.emit(2, "SURN", surname)
        for variant in person.get("name_variants", []):
            value = _clean(variant.get("value"))
            if not value or value == _clean(person.get("preferred_name", "")):
                continue
            alt_value, _, _ = format_name(value)
            self.emit(1, "NAME", alt_value)
            self.emit(2, "TYPE", self.name_type())
            self.cite(2, variant.get("source_ids"))

        self.emit(1, "SEX", SEX_TAG.get(person.get("sex", "unknown"), "U"))
        # RESN is a truthful standard marker, not redaction: nothing is hidden.
        if person.get("privacy") in ("living", "unknown"):
            self.resn_privacy(1)

        self.emit_person_events(person_id)
        for occupation in person.get("occupations", []):
            self.emit(1, "OCCU", occupation.get("value"))
            self.cite(2, occupation.get("source_ids"))

        self.emit_family_links(person_id)
        # Every source that names the person, cited or not elsewhere in the record.
        self.cite(1, self.linked_sources.get(person_id))

        if self.include_notes:
            for entry in person.get("notes", []):
                self.note(1, entry.get("text"), entry.get("source_ids"))

    def emit_person_events(self, person_id: str) -> None:
        for event_id in self.people[person_id].get("event_ids", []):
            event = self.events.get(event_id)
            if event is None:
                continue
            event_type = event.get("event_type")
            if event_type == "marriage":
                continue  # emitted on the FAM
            if not self.allowed(event.get("status")):
                continue
            role = next(
                (p.get("role") for p in event.get("participants", [])
                 if p.get("person_id") == person_id),
                None,
            )
            if role != "principal":
                continue
            tag = INDI_EVENT_TAGS.get(event_type, "EVEN")
            self.emit(1, tag)
            if tag == "EVEN":
                self.emit(2, "TYPE", event_type or "other")
            self.emit_date(2, event.get("date"))
            self.emit_place(2, event.get("place_id"), event.get("place_text"))
            self.cite(2, event.get("source_ids"), event.get("status"))
            self.emit_status_note(2, event.get("status"))

    def emit_family_links(self, person_id: str) -> None:
        for family_id in self.people[person_id].get("family_ids", []):
            family = self.families.get(family_id)
            if family is None:
                continue
            is_partner = any(
                partner.get("person_id") == person_id
                for partner in family.get("partners", [])
            )
            child = next(
                (child for child in family.get("children", [])
                 if child.get("person_id") == person_id),
                None,
            )
            if is_partner:
                self.pointer(1, "FAMS", family_id)
            if child is not None and self.child_linked(child):
                self.pointer(1, "FAMC", family_id)
                self.emit_status_note(2, self.child_link_status(child))

    def documented_child_xref(self, family_id: str, index: int) -> str:
        return f"DOC{xref(family_id)}_{index}"

    def emit_documented_children(self) -> None:
        """Synthetic minimal INDI records so attested collateral children reach
        the tree graph as real CHIL nodes (they have no repository person ID)."""
        for family_id in sorted(self.families):
            family = self.families[family_id]
            for index, documented in enumerate(family.get("documented_children", []), 1):
                child_xref = self.documented_child_xref(family_id, index)
                self.lines.append(f"0 @{child_xref}@ INDI")
                name_value, given, surname = format_name(documented.get("name", ""))
                self.emit(1, "NAME", name_value)
                if given:
                    self.emit(2, "GIVN", given)
                if surname:
                    self.emit(2, "SURN", surname)
                self.emit(1, "SEX", "U")
                self.pointer(1, "FAMC", family_id)
                marker = "Documented child, not individually modelled."
                lifespan = _clean(documented.get("lifespan"))
                if lifespan:
                    marker = f"{marker} Reported lifespan: {lifespan}."
                self.note(1, marker, documented.get("source_ids"))
                extra = _clean(documented.get("note"))
                if self.include_notes and extra:
                    self.note(1, extra)

    # -- families -----------------------------------------------------------
    def emit_family(self, family_id: str) -> None:
        family = self.families[family_id]
        self.lines.append(f"0 @{xref(family_id)}@ FAM")

        partners = family.get("partners", [])
        males = [p for p in partners
                 if self.people.get(p.get("person_id"), {}).get("sex") == "male"]
        females = [p for p in partners
                   if self.people.get(p.get("person_id"), {}).get("sex") == "female"]
        # HUSB/WIFE are partner slots: prefer a male (else a non-female) for HUSB, then
        # a female for WIFE, and never drop the second partner.
        husband = males[0] if males else next(
            (p for p in partners if not any(p is f for f in females)),
            partners[0] if partners else None,
        )
        wife = next((p for p in females if p is not husband), None) or next(
            (p for p in partners if p is not husband), None
        )
        if husband:
            self.pointer(1, "HUSB", husband["person_id"])
        if wife:
            self.pointer(1, "WIFE", wife["person_id"])

        rejected_children: list[dict] = []
        for child in family.get("children", []):
            child_id = child.get("person_id")
            if not child_id:
                continue
            if self.child_linked(child):
                self.pointer(1, "CHIL", child_id)
            elif self.child_link_status(child) == "rejected":
                rejected_children.append(child)
        for index, _documented in enumerate(family.get("documented_children", []), 1):
            self.lines.append(
                f"1 CHIL @{self.documented_child_xref(family_id, index)}@"
            )

        self.emit_marriage(family)

        for source_id in self.collect_parentage_sources(family):
            self.pointer(1, "SOUR", source_id)

        for child in rejected_children:
            self.emit_rejected_child_note(child)

        if self.include_notes:
            for entry in family.get("notes", []):
                self.note(1, entry.get("text"), entry.get("source_ids"))

    def emit_rejected_child_note(self, child: dict) -> None:
        """A child whose every parent link is rejected gets no CHIL/FAMC; this note
        keeps the disproven link visible, its sources cited at QUAY 0."""
        child_id = child.get("person_id")
        name = _clean(self.people.get(child_id, {}).get("preferred_name"))
        label = f"{child_id} ({name})" if name else child_id
        self.emit(1, "NOTE", f"Rejected child link: {label}. {STATUS_NOTE['rejected']}")
        source_ids: list[str] = []
        for relationship in child.get("parent_relationships", []):
            for source_id in relationship.get("source_ids", []):
                if source_id not in source_ids:
                    source_ids.append(source_id)
        self.cite(2, source_ids, "rejected")

    def emit_marriage(self, family: dict) -> None:
        # The family's own event_ids first; then a marriage whose spouses are exactly
        # the family's partners, which the family does not list.
        spouses = frozenset(
            p.get("person_id") for p in family.get("partners", []) if p.get("person_id")
        )
        candidates = [*family.get("event_ids", []),
                      *self.marriages_by_spouses.get(spouses, [])]
        marriage_event = None
        for event_id in candidates:
            event = self.events.get(event_id)
            if event and event.get("event_type") == "marriage" and self.allowed(
                event.get("status")
            ):
                marriage_event = event
                break

        relationship = family.get("partner_relationship")
        if marriage_event is not None:
            self.emit(1, "MARR")
            self.emit_date(2, marriage_event.get("date"))
            self.emit_place(
                2, marriage_event.get("place_id"), marriage_event.get("place_text")
            )
            self.cite(2, marriage_event.get("source_ids"), marriage_event.get("status"))
            self.emit_status_note(2, marriage_event.get("status"))
        elif isinstance(relationship, dict) and self.allowed(relationship.get("status")):
            self.emit(1, "MARR")
            self.cite(2, relationship.get("source_ids"), relationship.get("status"))
            self.emit_status_note(2, relationship.get("status"))

    def collect_parentage_sources(self, family: dict) -> list[str]:
        collected: list[str] = []
        seen: set[str] = set()
        for child in family.get("children", []):
            if not self.child_linked(child):
                continue
            for relationship in child.get("parent_relationships", []):
                status = relationship.get("status")
                if status == "rejected" or not self.allowed(status):
                    continue  # a rejected link's sources are never cited as plain fact
                for source_id in relationship.get("source_ids", []):
                    if source_id in self.sources and source_id not in seen:
                        seen.add(source_id)
                        collected.append(source_id)
        return collected

    # -- sources ------------------------------------------------------------
    def emit_sources(self) -> None:
        # Every loaded source, cited or not: one named only in linked_people (or in
        # nothing) still belongs in the full backup.
        repositories: dict[str, str] = {}
        for source_id in sorted(self.sources):
            source = self.sources[source_id]
            name = _clean((source.get("repository") or {}).get("name"))
            if name and name not in repositories:
                repositories[name] = f"REPO-{len(repositories) + 1:04d}"

        for name, repo_id in repositories.items():
            self.lines.append(f"0 @{xref(repo_id)}@ REPO")
            self.emit(1, "NAME", name)

        for source_id in sorted(self.sources):
            source = self.sources[source_id]
            self.lines.append(f"0 @{xref(source_id)}@ SOUR")
            self.emit(1, "TITL", source.get("title"))
            abstract = _clean(source.get("abstract"))
            if abstract:
                self.emit(1, "TEXT", abstract)
            repository = source.get("repository") or {}
            name = _clean(repository.get("name"))
            if name:
                self.pointer(1, "REPO", repositories[name])
                call_number = self.archival_reference(repository)
                if call_number:
                    self.emit(2, "CALN", call_number)
            classification = "; ".join(
                part for part in (
                    source.get("record_category"),
                    source.get("source_form"),
                    f"information {source.get('information_quality')}"
                    if source.get("information_quality") else None,
                    f"{source.get('evidence_type')} evidence"
                    if source.get("evidence_type") else None,
                ) if part
            )
            if classification:
                self.emit(1, "NOTE", f"Evidence classification: {classification}.")
            self.emit_private_source_detail(source_id, source)

    def emit_private_source_detail(self, source_id: str, source: dict) -> None:
        """Archival-only: transcription, private paths, and every scan page as OBJE."""
        transcription = _clean(source.get("transcription"))
        if transcription:
            self.emit(1, "NOTE", f"Transcription: {transcription}")
        repository = source.get("repository") or {}
        catalogue = _clean(repository.get("catalogue_reference"))
        if catalogue:
            self.emit(1, "NOTE", f"Archival reference: {catalogue}")
        repo_path = _clean(repository.get("repository_path"))
        if repo_path:
            self.emit(1, "NOTE", f"Repository file: {repo_path}")
        # The primary scan, then every continuation page in reading order.
        source_title = _clean(source.get("title"))
        refs = [source.get("digital_file"), *(source.get("additional_pages") or [])]
        for index, ref in enumerate(refs):
            if not isinstance(ref, dict):
                continue
            path = _clean(ref.get("path"))
            if not path:
                continue
            extension = path.rsplit(".", 1)[-1].lower()
            form_551, form_70 = MEDIA_FORMS.get(
                extension, (extension, "application/octet-stream")
            )
            title = source_title
            if index and title:
                title = f"{title} (additional page {index})"
            sha = _clean(ref.get("sha256"))
            if self.version == "5.5.1":
                self.emit(1, "OBJE")
                self.emit(2, "FILE", path)
                self.emit(3, "FORM", form_551)
                if title:
                    self.emit(2, "TITL", title)
                if sha:
                    self.emit(2, "NOTE", f"sha256: {sha}")
            else:
                obj_xref = f"OBJ{xref(source_id)}" + (f"_{index}" if index else "")
                self.lines.append(f"1 OBJE @{obj_xref}@")
                self.media.append((obj_xref, path, form_70, title, sha))

    def emit_media(self) -> None:
        """7.0 requires OBJE to be a record; emit the collected scan records."""
        for obj_xref, path, form, title, sha in self.media:
            self.lines.append(f"0 @{obj_xref}@ OBJE")
            self.emit(1, "FILE", path)
            self.emit(2, "FORM", form)
            if title:
                self.emit(2, "TITL", title)
            if sha:
                self.emit(1, "NOTE", f"sha256: {sha}")

    @staticmethod
    def archival_reference(repository: dict) -> str:
        parts: list[str] = []
        if repository.get("collection"):
            parts.append(_clean(repository["collection"]))
        if repository.get("series"):
            parts.append(_clean(repository["series"]))
        if repository.get("book"):
            parts.append(f"livro {_clean(repository['book'])}")
        if repository.get("volume"):
            parts.append(f"vol. {_clean(repository['volume'])}")
        if repository.get("page"):
            parts.append(f"fl. {_clean(repository['page'])}")
        if repository.get("record_number"):
            parts.append(f"nº {_clean(repository['record_number'])}")
        return ", ".join(parts)

    # -- driver -------------------------------------------------------------
    def build(self) -> str:
        self.emit_header()
        for person_id in sorted(self.people):
            self.emit_person(person_id)
        self.emit_documented_children()
        for family_id in sorted(self.families):
            self.emit_family(family_id)
        self.emit_sources()
        self.emit_media()
        self.emit(0, "TRLR")
        return "\n".join(self.lines) + "\n"


def build_gedcom(
    data_root: Path,
    *,
    version: str = "7.0",
    include_hypotheses: bool = True,
    include_notes: bool = True,
) -> str:
    return GedcomBuilder(
        data_root,
        version=version,
        include_hypotheses=include_hypotheses,
        include_notes=include_notes,
    ).build()


def write_gedzip(
    data_root: Path,
    output: Path,
    *,
    repo_root: Path | None = None,
    include_hypotheses: bool = True,
    include_notes: bool = True,
) -> tuple[int, list[str]]:
    """Write a GEDZIP (`.gdz`): a ZIP with the GEDCOM as ``gedcom.ged`` plus every
    referenced scan at its ``evidence/…`` path. 7.0 only. Returns (files bundled,
    missing paths)."""
    builder = GedcomBuilder(
        data_root, version="7.0",
        include_hypotheses=include_hypotheses, include_notes=include_notes,
    )
    text = builder.build()
    repo_root = repo_root or data_root.parent
    output.parent.mkdir(parents=True, exist_ok=True)
    bundled: set[str] = set()
    missing: list[str] = []
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("gedcom.ged", text)
        for _xref, path, *_ in builder.media:
            if path in bundled:
                continue
            source_file = repo_root / path
            if source_file.is_file():
                archive.write(source_file, arcname=path)
                bundled.add(path)
            else:
                missing.append(path)
    return len(bundled), missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, default=Path("data"))
    parser.add_argument(
        "--output", type=Path, default=Path("export/armond-family-history.ged")
    )
    parser.add_argument(
        "--gedcom-version", choices=SUPPORTED_VERSIONS, default="7.0",
        help="GEDCOM version to emit (default: 7.0)",
    )
    parser.add_argument(
        "--bundle", action="store_true",
        help="write a GEDZIP (.gdz) packaging the GEDCOM plus the scan files (7.0)",
    )
    parser.add_argument(
        "--exclude-hypotheses", action="store_true",
        help="omit hypothesis-level edges instead of flagging them",
    )
    parser.add_argument("--no-notes", action="store_true", help="omit NOTE text")
    args = parser.parse_args(argv)

    if args.bundle:
        output = args.output
        if output.suffix != ".gdz":
            output = output.with_suffix(".gdz")
        count, missing = write_gedzip(
            args.data_root, output, repo_root=args.data_root.parent,
            include_hypotheses=not args.exclude_hypotheses,
            include_notes=not args.no_notes,
        )
        print(f"Wrote {output} (GEDZIP 7.0, {count} scan file(s) bundled).")
        if missing:
            print(f"WARNING: {len(missing)} referenced scan(s) not found on disk:")
            for path in missing:
                print(f"  - {path}")
        return 0

    text = build_gedcom(
        args.data_root,
        version=args.gedcom_version,
        include_hypotheses=not args.exclude_hypotheses,
        include_notes=not args.no_notes,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text, encoding="utf-8")
    print(f"Wrote {args.output} (GEDCOM {args.gedcom_version}, "
          f"{len(text.splitlines())} lines).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
