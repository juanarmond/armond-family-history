"""Tests for the GEDCOM exporter and GEDZIP bundle.

The fixture is a small self-contained temp repository (not the live data) so the
tests stay deterministic and can exercise paths the real data may not currently
contain (e.g. a hypothesis- or rejected-level edge, and an on-disk scan).
"""

from __future__ import annotations

import re
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

from scripts.export_gedcom import (
    LINE_WRAP,
    SUPPORTED_VERSIONS,
    build_gedcom,
    split_for_conc,
    write_gedzip,
)


TRANSCRIPTION = "sob No 132 encontra-se o assento"
SCAN_PATH = "evidence/civil/CIV-0002-scan.jpg"


def _write(root: Path, directory: str, entity: dict) -> None:
    target = root / "data" / directory
    target.mkdir(parents=True, exist_ok=True)
    (target / f"{entity['id']}.yaml").write_text(
        yaml.safe_dump(entity, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )


class GedcomFixture:
    """A minimal repository exercising every export branch."""

    def __init__(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

        # A real (dummy) scan on disk so the GEDZIP bundle has something to pack.
        scan = self.root / SCAN_PATH
        scan.parent.mkdir(parents=True, exist_ok=True)
        scan.write_bytes(b"\xff\xd8\xff\xe0 fake jpeg bytes")

        _write(self.root, "places", {
            "id": "PL-0001",
            "preferred_name": "Carangola, Minas Gerais, Brazil",
            "coordinates": {"latitude": -20.73, "longitude": -42.03},
        })
        _write(self.root, "sources/civil", {
            "id": "CIV-0001",
            "title": "Civil birth registration of the child",
            "abstract": "Curated summary.",
            "record_category": "civil_registration",
            "source_form": "original",
            "information_quality": "primary",
            "evidence_type": "direct",
            "repository": {"name": "Cartorio de Carangola", "book": "2", "page": "142"},
            "private": False,
        })
        _write(self.root, "sources/civil", {
            "id": "CIV-0002",
            "title": "Record with a scan",
            "abstract": "Curated summary.",
            "record_category": "civil_registration",
            "source_form": "derivative",
            "information_quality": "mixed",
            "evidence_type": "direct",
            "repository": {"name": "Cartorio de Carangola", "repository_path": SCAN_PATH},
            "transcription": TRANSCRIPTION,
            "digital_file": {"path": SCAN_PATH, "sha256": "a" * 64},
            "private": True,
        })

        _write(self.root, "people", {
            "id": "P-0001", "preferred_name": "Example Living Person",
            "privacy": "living", "sex": "male",
            "event_ids": ["E-0004"], "family_ids": ["F-0001"], "notes": [],
        })
        _write(self.root, "people", {
            "id": "P-0002", "preferred_name": "Aristao Ferreira Armond",
            "privacy": "deceased", "sex": "male",
            "event_ids": ["E-0003"], "family_ids": ["F-0001"], "notes": [],
        })
        _write(self.root, "people", {
            "id": "P-0003", "preferred_name": "Liliosa Paz Armond",
            "privacy": "deceased", "sex": "female",
            "event_ids": ["E-0003", "E-0005"], "family_ids": ["F-0001"], "notes": [],
        })
        _write(self.root, "people", {
            "id": "P-0004", "preferred_name": "Geraldo Paz Armond",
            "privacy": "deceased", "sex": "male",
            "occupations": [{"value": "farmer", "source_ids": ["CIV-0001"]}],
            "event_ids": ["E-0001", "E-0002"], "family_ids": ["F-0001"],
            "notes": [{"text": "A modelled child.", "source_ids": ["CIV-0001"]}],
        })

        _write(self.root, "families", {
            "id": "F-0001",
            "partners": [
                {"person_id": "P-0002", "role": "spouse"},
                {"person_id": "P-0003", "role": "spouse"},
            ],
            "partner_relationship": {"status": "confirmed", "source_ids": ["CIV-0001"]},
            "children": [
                {"person_id": "P-0001", "parent_relationships": [
                    {"parent_id": "P-0002", "status": "confirmed",
                     "source_ids": ["CIV-0002"]}]},
                {"person_id": "P-0004", "parent_relationships": [
                    {"parent_id": "P-0002", "status": "confirmed",
                     "source_ids": ["CIV-0001"]}]},
            ],
            "documented_children": [
                {"name": "Marfiza Ferreira Armond", "lifespan": "1873-1962",
                 "source_ids": ["CIV-0001"]},
            ],
            "event_ids": ["E-0003"], "notes": [],
        })

        _write(self.root, "events", {
            "id": "E-0001", "event_type": "birth",
            "date": {"kind": "exact", "value": "1915-01-30"},
            "place_id": "PL-0001",
            "participants": [{"person_id": "P-0004", "role": "principal"},
                             {"person_id": "P-0002", "role": "parent"}],
            "status": "confirmed", "source_ids": ["CIV-0001"], "notes": [],
        })
        _write(self.root, "events", {
            "id": "E-0002", "event_type": "death",
            "date": {"kind": "approximate", "text": "about 1980", "earliest": 1980},
            "place_text": "Unknown",
            "participants": [{"person_id": "P-0004", "role": "principal"}],
            "status": "hypothesis", "source_ids": ["CIV-0001"], "notes": [],
        })
        _write(self.root, "events", {
            "id": "E-0003", "event_type": "marriage",
            "date": {"kind": "year", "year": 1910},
            "place_id": "PL-0001",
            "participants": [{"person_id": "P-0002", "role": "principal"},
                             {"person_id": "P-0003", "role": "principal"}],
            "status": "confirmed", "source_ids": ["CIV-0001"], "notes": [],
        })
        _write(self.root, "events", {
            "id": "E-0004", "event_type": "birth",
            "date": {"kind": "exact", "value": "1982-05-10"},
            "place_id": "PL-0001",
            "participants": [{"person_id": "P-0001", "role": "principal"}],
            "status": "confirmed", "source_ids": ["CIV-0002"], "notes": [],
        })
        _write(self.root, "events", {
            "id": "E-0005", "event_type": "death",
            "date": {"kind": "year", "year": 1970},
            "place_text": "Somewhere",
            "participants": [{"person_id": "P-0003", "role": "principal"}],
            "status": "rejected", "source_ids": ["CIV-0001"], "notes": [],
        })

    def cleanup(self) -> None:
        self._tmp.cleanup()


def _assert_well_formed(text: str) -> None:
    lines = text.splitlines()
    assert lines[0] == "0 HEAD"
    assert lines[-1] == "0 TRLR"
    previous = -1
    for number, line in enumerate(lines, 1):
        match = re.match(r"^(\d+) ", line)
        assert match, f"line {number} lacks a level: {line!r}"
        level = int(match.group(1))
        assert level <= previous + 1, f"level jump at line {number}: {line!r}"
        previous = level
    defined = set(re.findall(r"^0 @([^@]+)@ ", text, re.M)) | {"SUBM0001"}
    used = set(re.findall(r"@([^@]+)@", text))
    assert not (used - defined), f"dangling pointers: {sorted(used - defined)}"


def _record(text: str, xref: str) -> str:
    """The lines of one level-0 record, up to the next record."""
    return text.split(f"0 @{xref}@ ", 1)[1].split("\n0 ", 1)[0]


class ExportGedcomTest(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = GedcomFixture()
        self.addCleanup(self.fixture.cleanup)
        self.root = self.fixture.root / "data"

    def _add_second_family(self) -> None:
        """F-0002: two female partners, a child whose every parent link is rejected
        (P-0007) and a hypothesis-only child (P-0008)."""
        for person_id, name, sex in (
            ("P-0005", "Ana Maria Souza", "female"),
            ("P-0006", "Rosa Maria Souza", "female"),
            ("P-0007", "Gaspar Ferreira", "male"),
            ("P-0008", "Joana Souza", "female"),
        ):
            _write(self.fixture.root, "people", {
                "id": person_id, "preferred_name": name, "privacy": "deceased",
                "sex": sex, "event_ids": [], "family_ids": ["F-0002"], "notes": [],
            })

        def links(status: str, source_id: str) -> list[dict]:
            return [{"parent_id": parent, "status": status, "source_ids": [source_id]}
                    for parent in ("P-0005", "P-0006")]

        _write(self.fixture.root, "families", {
            "id": "F-0002",
            "partners": [{"person_id": "P-0005", "role": "spouse"},
                         {"person_id": "P-0006", "role": "spouse"}],
            "children": [
                {"person_id": "P-0007", "parent_relationships": links("rejected", "CIV-0001")},
                {"person_id": "P-0008", "parent_relationships": links("hypothesis", "CIV-0002")},
            ],
            "event_ids": [], "notes": [],
        })

    def test_rejected_child_links_become_a_note_not_chil_or_famc(self) -> None:
        self._add_second_family()
        for version in SUPPORTED_VERSIONS:
            text = build_gedcom(self.root, version=version)
            _assert_well_formed(text)
            family = _record(text, "F0002")
            self.assertNotIn("CHIL @P0007@", family, version)
            self.assertNotIn("FAMC @F0002@", _record(text, "P0007"), version)
            self.assertIn("1 NOTE Rejected child link: P-0007 (Gaspar Ferreira).", family)
            self.assertIn("2 SOUR @CIV0001@\n3 QUAY 0", family, version)
            # The rejected link's source is never cited as plain fact on the FAM.
            self.assertNotIn("\n1 SOUR @CIV0001@", family, version)

    def test_hypothesis_only_children_follow_include_hypotheses(self) -> None:
        self._add_second_family()
        text = build_gedcom(self.root, include_hypotheses=True)
        self.assertIn("1 CHIL @P0008@", _record(text, "F0002"))
        self.assertIn("1 FAMC @F0002@\n2 NOTE Unproven hypothesis",
                      _record(text, "P0008"))
        text = build_gedcom(self.root, include_hypotheses=False)
        _assert_well_formed(text)
        self.assertNotIn("CHIL @P0008@", _record(text, "F0002"))
        self.assertNotIn("FAMC @F0002@", _record(text, "P0008"))

    def test_no_partner_is_dropped_without_a_male(self) -> None:
        self._add_second_family()
        family = _record(build_gedcom(self.root), "F0002")
        self.assertIn("1 HUSB @P0005@", family)
        self.assertIn("1 WIFE @P0006@", family)

    def test_every_scan_page_is_referenced_and_bundled(self) -> None:
        extra = "evidence/civil/CIV-0002-scan-p2.jpg"
        (self.fixture.root / extra).write_bytes(b"\xff\xd8\xff\xe0 page two")
        source = yaml.safe_load(
            (self.root / "sources/civil/CIV-0002.yaml").read_text(encoding="utf-8")
        )
        source["additional_pages"] = [{"path": extra, "sha256": "b" * 64}]
        _write(self.fixture.root, "sources/civil", source)
        for version in SUPPORTED_VERSIONS:
            text = build_gedcom(self.root, version=version)
            _assert_well_formed(text)
            self.assertIn(f"FILE {SCAN_PATH}", text, version)
            self.assertIn(f"FILE {extra}", text, version)
            self.assertIn("sha256: " + "b" * 64, text, version)
        out = self.fixture.root / "backup.gdz"
        count, missing = write_gedzip(self.root, out, repo_root=self.fixture.root)
        self.assertEqual((count, missing), (2, []))
        with zipfile.ZipFile(out) as archive:
            self.assertIn(extra, archive.namelist())

    def test_uncited_sources_are_exported_and_linked_people_cited(self) -> None:
        _write(self.fixture.root, "sources/government", {
            "id": "GOV-0001", "title": "A list naming the child, cited nowhere",
            "linked_people": ["P-0004"],
        })
        _write(self.fixture.root, "sources/government", {
            "id": "GOV-0002", "title": "A record linked to nobody",
        })
        for version in SUPPORTED_VERSIONS:
            text = build_gedcom(self.root, version=version)
            _assert_well_formed(text)
            self.assertIn("\n0 @GOV0001@ SOUR\n", text, version)
            self.assertIn("\n0 @GOV0002@ SOUR\n", text, version)
            self.assertIn("\n1 SOUR @GOV0001@", _record(text, "P0004"), version)

    def test_marriage_is_matched_by_its_spouses_when_the_family_omits_it(self) -> None:
        family = yaml.safe_load(
            (self.root / "families/F-0001.yaml").read_text(encoding="utf-8")
        )
        family["event_ids"] = []
        _write(self.fixture.root, "families", family)
        event = yaml.safe_load(
            (self.root / "events/E-0003.yaml").read_text(encoding="utf-8")
        )
        for participant in event["participants"]:
            participant["role"] = "spouse"
        _write(self.fixture.root, "events", event)
        fam = _record(build_gedcom(self.root), "F0001")
        self.assertIn("1 MARR\n2 DATE 1910", fam)

    def test_conc_split_keeps_every_space_and_the_octet_cap(self) -> None:
        # A space falls exactly on the old 200-character boundary.
        text = "a" * (LINE_WRAP - 1) + " " + "word " * 60 + "çãé" * 80
        chunks = split_for_conc(text)
        self.assertEqual("".join(chunks), text)
        for chunk in chunks:
            self.assertLessEqual(len(chunk.encode("utf-8")), LINE_WRAP)
            self.assertFalse(chunk.startswith(" ") or chunk.endswith(" "), repr(chunk))

        person = yaml.safe_load((self.root / "people/P-0004.yaml").read_text(encoding="utf-8"))
        person["notes"] = [{"text": text}]
        _write(self.fixture.root, "people", person)
        ged = build_gedcom(self.root, version="5.5.1")
        _assert_well_formed(ged)
        lines = _record(ged, "P0004").splitlines()
        start = next(i for i, line in enumerate(lines) if line.startswith("1 NOTE a"))
        rejoined = lines[start][len("1 NOTE "):]
        for line in lines[start + 1:]:
            if not line.startswith("2 CONC "):
                break
            rejoined += line[len("2 CONC "):]
        self.assertEqual(rejoined, text)

    def test_both_versions_are_well_formed(self) -> None:
        for version in SUPPORTED_VERSIONS:
            text = build_gedcom(self.root, version=version)
            _assert_well_formed(text)
            # 4 modelled people + 1 synthetic documented child
            self.assertEqual(len(re.findall(r"^0 @\S+@ INDI$", text, re.M)), 5, version)
            self.assertEqual(len(re.findall(r"^0 @\S+@ FAM$", text, re.M)), 1, version)

    def test_version_70_header_markers(self) -> None:
        text = build_gedcom(self.root, version="7.0")
        self.assertIn("2 VERS 7.0", text)
        self.assertNotIn("1 CHAR", text)          # removed in 7.0
        self.assertIn("1 LANG pt-BR", text)        # BCP-47 tag
        self.assertIn("1 RESN PRIVACY", text)      # uppercase enum, truthful marker
        self.assertNotIn("\n2 CONC ", text)        # CONC removed in 7.0
        self.assertNotIn("\n3 CONC ", text)

    def test_version_551_header_markers(self) -> None:
        text = build_gedcom(self.root, version="5.5.1")
        self.assertIn("2 VERS 5.5.1", text)
        self.assertIn("1 CHAR UTF-8", text)
        self.assertIn("1 LANG Portuguese", text)
        self.assertIn("1 RESN privacy", text)

    def test_full_backup_includes_everything(self) -> None:
        # No redaction: living people in full, transcriptions, scans and hashes.
        for version in SUPPORTED_VERSIONS:
            text = build_gedcom(self.root, version=version)
            self.assertIn("1 NAME Example Living /Person/", text, version)  # living
            self.assertIn("10 MAY 1982", text, version)                        # living DOB
            self.assertIn(f"Transcription: {TRANSCRIPTION}", text, version)
            self.assertIn(f"FILE {SCAN_PATH}", text, version)
            self.assertIn("sha256: " + "a" * 64, text, version)

    def test_sex_drives_husband_and_wife(self) -> None:
        text = build_gedcom(self.root)
        fam = text.split("0 @F0001@ FAM", 1)[1]
        self.assertIn("1 HUSB @P0002@", fam)  # male
        self.assertIn("1 WIFE @P0003@", fam)  # female
        self.assertIn("1 SEX M", text)
        self.assertIn("1 SEX F", text)

    def test_documented_child_becomes_a_synthetic_individual(self) -> None:
        text = build_gedcom(self.root)
        self.assertIn("\n0 @DOCF0001_1@ INDI\n", text)
        self.assertIn("1 NAME Marfiza Ferreira /Armond/", text)
        self.assertIn("1 FAMC @F0001@", text)
        self.assertIn("\n1 CHIL @DOCF0001_1@", text)
        self.assertIn("Documented child, not individually modelled", text)
        self.assertNotIn("1 NOTE None", text)  # missing optional fields stay absent

    def test_rejected_edges_are_flagged_not_asserted(self) -> None:
        text = build_gedcom(self.root)
        self.assertIn("REJECTED", text)
        self.assertIn("3 QUAY 0", text)  # rejected → quality 0
        self.assertIn("1970", text)      # the rejected death date is present

    def test_hypotheses_are_flagged_by_default(self) -> None:
        text = build_gedcom(self.root, include_hypotheses=True)
        self.assertIn("Unproven hypothesis", text)
        self.assertIn("3 QUAY 1", text)

    def test_hypotheses_can_be_excluded(self) -> None:
        text = build_gedcom(self.root, include_hypotheses=False)
        self.assertNotIn("Unproven hypothesis", text)
        self.assertNotIn("3 QUAY 1", text)

    def test_gedzip_bundles_gedcom_and_scans(self) -> None:
        out = self.fixture.root / "backup.gdz"
        count, missing = write_gedzip(self.root, out, repo_root=self.fixture.root)
        self.assertEqual(missing, [])
        self.assertGreaterEqual(count, 1)
        with zipfile.ZipFile(out) as archive:
            names = archive.namelist()
            self.assertIn("gedcom.ged", names)       # GEDZIP requires this name
            self.assertIn(SCAN_PATH, names)          # the actual scan is packed in
            ged = archive.read("gedcom.ged").decode("utf-8")
            self.assertIn("2 VERS 7.0", ged)         # GEDZIP is 7.0
            self.assertIn(f"FILE {SCAN_PATH}", ged)

    def test_gedzip_reports_missing_scans(self) -> None:
        # Remove the on-disk scan; the bundle still writes and reports it missing.
        (self.fixture.root / SCAN_PATH).unlink()
        out = self.fixture.root / "backup.gdz"
        count, missing = write_gedzip(self.root, out, repo_root=self.fixture.root)
        self.assertEqual(count, 0)
        self.assertIn(SCAN_PATH, missing)


if __name__ == "__main__":
    unittest.main()
