from __future__ import annotations

import copy
import base64
import hashlib
import tempfile
import unittest
from pathlib import Path
from typing import Any

import yaml

from scripts.validate_data import ValidationResult, validate_repository


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = PROJECT_ROOT / "schemas"


class RepositoryFixture:
    def __init__(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        for directory in (
            "people", "families", "events", "places", "sources/civil", "fan",
        ):
            (self.root / "data" / directory).mkdir(parents=True, exist_ok=True)
        self.documents = self._base_documents()
        self.ledger = {
            "version": 2,
            "reserved_ids": {
                "people": [],
                "families": [],
                "events": [],
                "places": [],
                "civil": [],
                "government": [],
                "parish": [],
                "probate": [],
                "newspapers": [],
                "publications": [],
                "family-recollection": [],
                "fan": [],
            },
            "retired_ids": {
                "people": [],
                "families": [],
                "events": [],
                "places": [],
                "civil": [],
                "government": [],
                "parish": [],
                "probate": [],
                "newspapers": [],
                "publications": [],
                "family-recollection": [],
                "fan": [],
            },
        }
        self.write_all()

    def cleanup(self) -> None:
        self.temporary_directory.cleanup()

    @staticmethod
    def _base_documents() -> dict[str, dict[str, dict[str, Any]]]:
        source = {
            "schema_version": 1,
            "id": "CIV-0001",
            "title": "Example civil registration",
            "record_type": "civil birth registration",
            "record_category": "civil_registration",
            "source_form": "original",
            "information_quality": "primary",
            "evidence_type": "direct",
            "usage": "evidence",
            "repository": {"name": "Example civil registry"},
            "access_date": "2026-07-28",
            "language": "Portuguese",
            "abstract": "Synthetic fixture used only for validator tests.",
            "reliability": {
                "assessment": "Direct test evidence; not a genealogical claim."
            },
            "linked_people": ["P-0001", "P-0002"],
            "linked_families": ["F-0001"],
            "linked_events": ["E-0001", "E-0002"],
            "linked_places": [],
            "private": True,
        }
        people = {
            "P-0001": {
                "schema_version": 1,
                "id": "P-0001",
                "preferred_name": "Example Parent",
                "privacy": "deceased",
                "name_variants": [
                    {
                        "value": "Example Parent",
                        "type": "source",
                        "source_ids": ["CIV-0001"],
                    }
                ],
                "event_ids": ["E-0001"],
                "family_ids": ["F-0001"],
                "notes": [],
            },
            "P-0002": {
                "schema_version": 1,
                "id": "P-0002",
                "preferred_name": "Example Child",
                "privacy": "deceased",
                "name_variants": [
                    {
                        "value": "Example Child",
                        "type": "source",
                        "source_ids": ["CIV-0001"],
                    }
                ],
                "event_ids": ["E-0002"],
                "family_ids": ["F-0001"],
                "notes": [],
            },
        }
        events = {
            "E-0001": {
                "schema_version": 1,
                "id": "E-0001",
                "event_type": "birth",
                "date": {"kind": "exact", "value": "1900-01-01"},
                "place_text": "Example place",
                "participants": [{"person_id": "P-0001", "role": "principal"}],
                "status": "confirmed",
                "source_ids": ["CIV-0001"],
                "notes": [],
            },
            "E-0002": {
                "schema_version": 1,
                "id": "E-0002",
                "event_type": "birth",
                "date": {"kind": "exact", "value": "1930-01-01"},
                "place_text": "Example place",
                "participants": [{"person_id": "P-0002", "role": "principal"}],
                "status": "confirmed",
                "source_ids": ["CIV-0001"],
                "notes": [],
            },
        }
        family = {
            "schema_version": 1,
            "id": "F-0001",
            "partners": [{"person_id": "P-0001", "role": "parent"}],
            "children": [
                {
                    "person_id": "P-0002",
                    "parent_relationships": [
                        {
                            "parent_id": "P-0001",
                            "relationship_type": "biological",
                            "status": "confirmed",
                            "source_ids": ["CIV-0001"],
                            "notes": [],
                        }
                    ],
                    "notes": [],
                }
            ],
            "event_ids": [],
            "notes": [],
        }
        return {
            "people": people,
            "families": {"F-0001": family},
            "events": events,
            "places": {},
            "sources": {"CIV-0001": source},
        }

    def write_yaml(self, relative_path: str, value: Any) -> None:
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            yaml.safe_dump(value, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )

    def write_all(self) -> None:
        for kind, documents in self.documents.items():
            for identifier, document in documents.items():
                subdir = "sources/civil" if kind == "sources" else kind
                self.write_yaml(f"data/{subdir}/{identifier}.yaml", document)
        self.write_yaml("data/id-ledger.yaml", self.ledger)
        self.write_yaml(
            "data/document-inventory.yaml", {"version": 1, "documents": []}
        )
        self.write_yaml(
            "data/record-coverage.yaml",
            {
                "version": 1,
                "scope": "deceased-direct-ancestors",
                "people": [],
            },
        )

    def rewrite(self) -> None:
        for kind, documents in self.documents.items():
            for identifier, document in documents.items():
                subdir = "sources/civil" if kind == "sources" else kind
                self.write_yaml(f"data/{subdir}/{identifier}.yaml", document)
        self.write_yaml("data/id-ledger.yaml", self.ledger)
        inventory_path = self.root / "data/document-inventory.yaml"
        if not inventory_path.exists():
            self.write_yaml(
                "data/document-inventory.yaml", {"version": 1, "documents": []}
            )
        coverage_path = self.root / "data/record-coverage.yaml"
        if not coverage_path.exists():
            self.write_yaml(
                "data/record-coverage.yaml",
                {
                    "version": 1,
                    "scope": "deceased-direct-ancestors",
                    "people": [],
                },
            )

    def validate(self) -> ValidationResult:
        return validate_repository(self.root, schema_dir=SCHEMA_DIR)


class ValidateDataTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = RepositoryFixture()

    def tearDown(self) -> None:
        self.fixture.cleanup()

    def assert_issue(
        self, result: ValidationResult, severity: str, text: str
    ) -> None:
        matching = [
            issue
            for issue in result.issues
            if issue.severity == severity and text in issue.message
        ]
        self.assertTrue(
            matching,
            f"Expected {severity!r} containing {text!r}; got "
            f"{[issue.render() for issue in result.issues]}",
        )

    def test_valid_repository_passes(self) -> None:
        result = self.fixture.validate()
        self.assertEqual((), result.errors)
        self.assertEqual((), result.warnings)
        self.assertEqual(6, result.entity_count)

    def test_person_event_link_must_be_reciprocal(self) -> None:
        # P-0001 claims E-0002, whose participants list only P-0002.
        self.fixture.documents["people"]["P-0001"]["event_ids"] = ["E-0001", "E-0002"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "does not name P-0001 as a participant")

    def test_family_membership_must_be_reciprocal(self) -> None:
        # F-0001 lists P-0002 as a child, but P-0002 no longer lists F-0001.
        self.fixture.documents["people"]["P-0002"]["family_ids"] = []
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "P-0002.family_ids omits F-0001")

    def test_event_source_link_must_be_reciprocal(self) -> None:
        # E-0001 cites CIV-0001, but CIV-0001 no longer lists E-0001 back.
        self.fixture.documents["sources"]["CIV-0001"]["linked_events"] = ["E-0002"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "CIV-0001.linked_events")

    def test_person_occupations_are_optional_and_source_qualified(self) -> None:
        self.fixture.documents["people"]["P-0001"]["occupations"] = [
            {"value": "lavrador", "source_ids": ["CIV-0001"]}
        ]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)
        self.assertEqual((), result.warnings)

    def test_person_occupation_requires_a_source(self) -> None:
        self.fixture.documents["people"]["P-0001"]["occupations"] = [
            {"value": "lavrador"}
        ]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "source_ids")

    def test_missing_empty_entity_directory_is_allowed(self) -> None:
        (self.fixture.root / "data/places").rmdir()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)

    def test_missing_cross_reference_is_an_error(self) -> None:
        self.fixture.documents["people"]["P-0001"]["event_ids"] = ["E-9999"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "reference 'E-9999' does not resolve")

    def test_valid_document_inventory_entry_passes(self) -> None:
        content = b"privacy-reviewed synthetic document"
        evidence_path = self.fixture.root / "evidence/civil/test-record.bin"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(content)
        self.fixture.write_yaml(
            "data/document-inventory.yaml",
            {
                "version": 1,
                "documents": [
                    {
                        "inventory_id": "DOC-0001",
                        "status": "reviewed",
                        "added_date": "2026-07-28",
                        "apparent_record_type": "synthetic civil record",
                        "apparent_people": ["Example Person"],
                        "apparent_event": "other",
                        "image_quality": "adequate",
                        "provenance": "Synthetic validator fixture.",
                        "rights_status": "private-research",
                        "files": [
                            {
                                "path": "evidence/civil/test-record.bin",
                                "sha256": hashlib.sha256(content).hexdigest(),
                                "media_type": "application/octet-stream",
                                "role": "primary",
                                "preservation": {
                                    "acquisition_method": "owner-supplied",
                                    "resolution_status": "original-file",
                                },
                                "privacy_review": "cleared",
                                "sensitive_content": [],
                            }
                        ],
                        "duplicate_of": None,
                        "proposed_source_id": None,
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assertEqual((), result.errors)

    def test_inventory_checksum_mismatch_is_an_error(self) -> None:
        evidence_path = self.fixture.root / "evidence/civil/test-record.bin"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(b"synthetic document")
        self.fixture.write_yaml(
            "data/document-inventory.yaml",
            {
                "version": 1,
                "documents": [
                    {
                        "inventory_id": "DOC-0001",
                        "status": "intake",
                        "added_date": "2026-07-28",
                        "apparent_record_type": "synthetic record",
                        "apparent_people": [],
                        "apparent_event": "unknown",
                        "image_quality": "unreviewed",
                        "provenance": "Synthetic validator fixture.",
                        "rights_status": "unknown",
                        "files": [
                            {
                                "path": "evidence/civil/test-record.bin",
                                "sha256": "0" * 64,
                                "role": "primary",
                                "privacy_review": "pending",
                                "sensitive_content": [],
                            }
                        ],
                        "duplicate_of": None,
                        "proposed_source_id": None,
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(result, "error", "checksum does not match")

    def test_tiff_dimensions_are_read_from_either_byte_order(self) -> None:
        from io import BytesIO

        from PIL import Image

        from scripts.validation.inventory import tiff_dimensions

        buffer = BytesIO()
        Image.new("RGB", (37, 23)).save(buffer, format="TIFF", compression="tiff_lzw")
        self.assertEqual(tiff_dimensions(buffer.getvalue()), (37, 23))  # little-endian, LZW
        # A minimal big-endian file: width as SHORT, height as LONG.
        big_endian = (
            b"MM\x00*" + (8).to_bytes(4, "big") + (2).to_bytes(2, "big")
            + (256).to_bytes(2, "big") + (3).to_bytes(2, "big") + (1).to_bytes(4, "big") + (37).to_bytes(2, "big") + b"\x00\x00"
            + (257).to_bytes(2, "big") + (4).to_bytes(2, "big") + (1).to_bytes(4, "big") + (23).to_bytes(4, "big")
            + (0).to_bytes(4, "big")
        )
        self.assertEqual(tiff_dimensions(big_endian), (37, 23))
        self.assertIsNone(tiff_dimensions(b"not a tiff"))

    def test_inventory_image_dimensions_must_match_encoded_file(self) -> None:
        content = base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4"
            "nGNgYAAAAAMAASsJTYQAAAAASUVORK5CYII="
        )
        evidence_path = self.fixture.root / "evidence/civil/test-record.png"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(content)
        self.fixture.write_yaml(
            "data/document-inventory.yaml",
            {
                "version": 1,
                "documents": [
                    {
                        "inventory_id": "DOC-0001",
                        "status": "reviewed",
                        "added_date": "2026-07-28",
                        "apparent_record_type": "synthetic image",
                        "apparent_people": [],
                        "apparent_event": "other",
                        "image_quality": "adequate",
                        "provenance": "Synthetic validator fixture.",
                        "rights_status": "private-research",
                        "files": [
                            {
                                "path": "evidence/civil/test-record.png",
                                "sha256": hashlib.sha256(content).hexdigest(),
                                "media_type": "image/png",
                                "role": "primary",
                                "preservation": {
                                    "acquisition_method": "owner-supplied",
                                    "resolution_status": "original-file",
                                    "pixel_width": 2,
                                    "pixel_height": 1,
                                },
                                "privacy_review": "cleared",
                                "sensitive_content": [],
                            }
                        ],
                        "duplicate_of": None,
                        "proposed_source_id": None,
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(result, "error", "do not match encoded image dimensions")

    def test_reviewed_inventory_requires_privacy_clearance(self) -> None:
        content = b"synthetic document"
        evidence_path = self.fixture.root / "evidence/civil/test-record.bin"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(content)
        self.fixture.write_yaml(
            "data/document-inventory.yaml",
            {
                "version": 1,
                "documents": [
                    {
                        "inventory_id": "DOC-0001",
                        "status": "reviewed",
                        "added_date": "2026-07-28",
                        "apparent_record_type": "synthetic record",
                        "apparent_people": [],
                        "apparent_event": "unknown",
                        "image_quality": "adequate",
                        "provenance": "Synthetic validator fixture.",
                        "rights_status": "private-research",
                        "files": [
                            {
                                "path": "evidence/civil/test-record.bin",
                                "sha256": hashlib.sha256(content).hexdigest(),
                                "role": "primary",
                                "privacy_review": "pending",
                                "sensitive_content": [],
                            }
                        ],
                        "duplicate_of": None,
                        "proposed_source_id": None,
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "reviewed or catalogued documents require every retained file",
        )

    def test_catalogued_inventory_must_match_source_file(self) -> None:
        inventory_content = b"catalogued inventory file"
        source_content = b"different source file"
        inventory_path = self.fixture.root / "evidence/civil/inventory.bin"
        source_path = self.fixture.root / "evidence/civil/source.bin"
        inventory_path.parent.mkdir(parents=True)
        inventory_path.write_bytes(inventory_content)
        source_path.write_bytes(source_content)
        self.fixture.documents["sources"]["CIV-0001"]["digital_file"] = {
            "path": "evidence/civil/source.bin",
            "sha256": hashlib.sha256(source_content).hexdigest(),
        }
        self.fixture.rewrite()
        self.fixture.write_yaml(
            "data/document-inventory.yaml",
            {
                "version": 1,
                "documents": [
                    {
                        "inventory_id": "DOC-0001",
                        "status": "catalogued",
                        "added_date": "2026-07-28",
                        "apparent_record_type": "synthetic record",
                        "apparent_people": ["Example Person"],
                        "apparent_event": "other",
                        "image_quality": "adequate",
                        "provenance": "Synthetic validator fixture.",
                        "rights_status": "private-research",
                        "files": [
                            {
                                "path": "evidence/civil/inventory.bin",
                                "sha256": hashlib.sha256(
                                    inventory_content
                                ).hexdigest(),
                                "media_type": "application/octet-stream",
                                "role": "primary",
                                "privacy_review": "cleared",
                                "sensitive_content": [],
                            }
                        ],
                        "duplicate_of": None,
                        "proposed_source_id": "CIV-0001",
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "no inventoried path and checksum match CIV-0001.digital_file",
        )

    def test_record_coverage_rejects_living_person(self) -> None:
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        self.fixture.rewrite()
        self.fixture.write_yaml(
            "data/record-coverage.yaml",
            {
                "version": 1,
                "scope": "deceased-direct-ancestors",
                "people": [
                    {
                        "person_id": "P-0001",
                        "external_profiles": [],
                        "records": [
                            {
                                "record_type": "birth",
                                "status": "catalogued",
                                "source_ids": ["CIV-0001"],
                                "last_reviewed": "2026-07-28",
                                "notes": [],
                            }
                        ],
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "living person P-0001 must not appear in this ledger"
        )

    def test_record_coverage_source_must_link_to_person(self) -> None:
        self.fixture.documents["sources"]["CIV-0001"]["linked_people"] = ["P-0002"]
        self.fixture.rewrite()
        self.fixture.write_yaml(
            "data/record-coverage.yaml",
            {
                "version": 1,
                "scope": "deceased-direct-ancestors",
                "people": [
                    {
                        "person_id": "P-0001",
                        "external_profiles": [],
                        "records": [
                            {
                                "record_type": "birth",
                                "status": "catalogued",
                                "source_ids": ["CIV-0001"],
                                "last_reviewed": "2026-07-28",
                                "notes": [],
                            }
                        ],
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "CIV-0001 is not linked to coverage person P-0001"
        )

    def test_inventory_sequence_gap_is_an_error(self) -> None:
        self.fixture.write_yaml(
            "data/document-inventory.yaml",
            {
                "version": 1,
                "documents": [
                    {
                        "inventory_id": "DOC-0002",
                        "status": "intake",
                        "added_date": "2026-07-28",
                        "apparent_record_type": "synthetic record",
                        "apparent_people": [],
                        "apparent_event": "unknown",
                        "image_quality": "unreviewed",
                        "provenance": "Synthetic validator fixture.",
                        "rights_status": "unknown",
                        "files": [
                            {
                                "path": "evidence/missing.bin",
                                "sha256": "0" * 64,
                                "role": "primary",
                                "privacy_review": "pending",
                                "sensitive_content": [],
                            }
                        ],
                        "duplicate_of": None,
                        "proposed_source_id": None,
                        "notes": [],
                    }
                ],
            },
        )
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "inventory sequence has unaccounted identifiers"
        )

    def test_collaborative_tree_cannot_confirm_conclusion(self) -> None:
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["record_category"] = "collaborative_tree"
        source["source_form"] = "authored_narrative"
        source["information_quality"] = "secondary"
        source["evidence_type"] = "undetermined"
        source["usage"] = "lead_only"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "confirmed conclusion requires direct primary information",
        )

    def test_collaborative_tree_must_be_a_lead(self) -> None:
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["record_category"] = "collaborative_tree"
        source["source_form"] = "authored_narrative"
        source["information_quality"] = "secondary"
        source["evidence_type"] = "undetermined"
        source["usage"] = "evidence"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "collaborative trees must use usage 'lead_only'"
        )

    def test_collaborative_tree_alone_is_not_strong_evidence(self) -> None:
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["record_category"] = "collaborative_tree"
        source["source_form"] = "authored_narrative"
        source["information_quality"] = "secondary"
        source["evidence_type"] = "undetermined"
        source["usage"] = "lead_only"
        self.fixture.documents["events"]["E-0001"]["status"] = "strong-evidence"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "strong-evidence conclusion is supported only by lead, "
            "recollection or published-narrative sources",
        )

    def test_published_genealogy_alone_is_not_strong_evidence(self) -> None:
        # A published genealogy is evidence, but an authored narrative: alone it
        # supports a hypothesis, never strong evidence.
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["record_category"] = "published_genealogy"
        source["source_form"] = "authored_narrative"
        source["information_quality"] = "secondary"
        source["evidence_type"] = "direct"
        self.fixture.documents["events"]["E-0001"]["status"] = "strong-evidence"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "strong-evidence conclusion is supported only by lead, "
            "recollection or published-narrative sources",
        )

    def test_published_genealogy_with_a_record_can_be_strong_evidence(self) -> None:
        # The same genealogy alongside an original record clears the bar.
        record = copy.deepcopy(self.fixture.documents["sources"]["CIV-0001"])
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["record_category"] = "published_genealogy"
        source["source_form"] = "authored_narrative"
        source["information_quality"] = "secondary"
        record["id"] = "CIV-0002"
        record["evidence_type"] = "indirect"
        self.fixture.documents["sources"]["CIV-0002"] = record
        event = self.fixture.documents["events"]["E-0001"]
        event["status"] = "strong-evidence"
        event["source_ids"] = ["CIV-0001", "CIV-0002"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertFalse(
            [issue for issue in result.errors if "strong-evidence" in issue.message],
            result.errors,
        )

    def test_certified_official_derivative_can_confirm_conclusion(self) -> None:
        # A certified copy of an official record (derivative form, direct
        # primary information) may support a confirmed conclusion.
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["source_form"] = "derivative"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)

    def test_recollection_derivative_cannot_confirm_conclusion(self) -> None:
        # A weak-category source cannot confirm even in derivative form.
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["source_form"] = "derivative"
        source["record_category"] = "family_recollection"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "confirmed conclusion requires direct primary information",
        )

    def test_two_original_indirect_sources_can_confirm_conclusion(self) -> None:
        first_source = self.fixture.documents["sources"]["CIV-0001"]
        first_source["evidence_type"] = "indirect"
        second_source = copy.deepcopy(first_source)
        second_source["id"] = "CIV-0002"
        second_source["title"] = "Second independent civil registration"
        self.fixture.documents["sources"]["CIV-0002"] = second_source
        for event in self.fixture.documents["events"].values():
            event["source_ids"].append("CIV-0002")
        self.fixture.documents["families"]["F-0001"]["children"][0][
            "parent_relationships"
        ][0]["source_ids"].append("CIV-0002")
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)

    def test_entity_without_schema_version_is_an_error(self) -> None:
        del self.fixture.documents["people"]["P-0001"]["schema_version"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "'schema_version' is a required property")

    def test_uncontrolled_parent_relationship_type_is_an_error(self) -> None:
        relationship = self.fixture.documents["families"]["F-0001"]["children"][0][
            "parent_relationships"
        ][0]
        relationship["relationship_type"] = "probably-parent"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "is not one of")

    def test_other_parent_relationship_requires_detail(self) -> None:
        relationship = self.fixture.documents["families"]["F-0001"]["children"][0][
            "parent_relationships"
        ][0]
        relationship["relationship_type"] = "other"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "'relationship_detail' is a required property"
        )

    def test_parent_relationships_for_child_require_distinct_parents(self) -> None:
        relationships = self.fixture.documents["families"]["F-0001"]["children"][0][
            "parent_relationships"
        ]
        relationships.append(copy.deepcopy(relationships[0]))
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "parent IDs must be distinct for each child"
        )

    def test_two_reported_parents_do_not_require_partner_relationship(self) -> None:
        second_parent = copy.deepcopy(self.fixture.documents["people"]["P-0001"])
        second_parent["id"] = "P-0003"
        second_parent["preferred_name"] = "Second Example Parent"
        second_parent["name_variants"][0]["value"] = "Second Example Parent"
        second_parent["event_ids"] = []
        self.fixture.documents["people"]["P-0003"] = second_parent
        self.fixture.documents["sources"]["CIV-0001"]["linked_people"].append(
            "P-0003"
        )
        family = self.fixture.documents["families"]["F-0001"]
        family["partners"].append({"person_id": "P-0003", "role": "parent"})
        family["children"][0]["parent_relationships"].append(
            {
                "parent_id": "P-0003",
                "relationship_type": "unknown",
                "status": "confirmed",
                "source_ids": ["CIV-0001"],
                "notes": [],
            }
        )
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)

    def test_partner_role_requires_sourced_partner_relationship(self) -> None:
        self.fixture.documents["families"]["F-0001"]["partners"][0][
            "role"
        ] = "partner"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "'partner_relationship' is a required property"
        )

    def test_uncontrolled_event_participant_role_is_an_error(self) -> None:
        participant = self.fixture.documents["events"]["E-0001"]["participants"][0]
        participant["role"] = "mysterious-relative"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "is not one of")

    def test_other_event_role_requires_detail(self) -> None:
        participant = self.fixture.documents["events"]["E-0001"]["participants"][0]
        participant["role"] = "other"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "'role_detail' is a required property")

    def test_parent_born_after_child_is_an_error(self) -> None:
        parent_birth = self.fixture.documents["events"]["E-0001"]
        parent_birth["date"] = {"kind": "exact", "value": "1940-01-01"}
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "is born on or after child")

    def test_a_parent_born_after_the_childs_baptism_is_an_error(self) -> None:
        # A baptism bounds the birth from above, so a child known only by baptism is
        # still checked against a parent's birth.
        self.fixture.documents["events"]["E-0002"]["event_type"] = "baptism"
        parent_birth = self.fixture.documents["events"]["E-0001"]
        parent_birth["date"] = {"kind": "exact", "value": "1940-01-01"}
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "is born on or after child")

    def test_possible_duplicate_identity_is_a_warning(self) -> None:
        duplicate = copy.deepcopy(self.fixture.documents["people"]["P-0001"])
        duplicate["id"] = "P-0003"
        duplicate["event_ids"] = []
        duplicate["family_ids"] = []
        self.fixture.documents["people"]["P-0003"] = duplicate
        self.fixture.documents["sources"]["CIV-0001"]["linked_people"].append(
            "P-0003"
        )
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)
        self.assert_issue(result, "warning", "possible duplicate identity")

    def test_unaccounted_identifier_gap_is_an_error(self) -> None:
        self.fixture.ledger["reserved_ids"]["people"] = ["P-0004"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "allocated sequence has unaccounted identifiers"
        )

    def test_current_and_reserved_identifiers_cannot_overlap(self) -> None:
        self.fixture.ledger["reserved_ids"]["people"] = ["P-0001"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "current and reserved identifiers overlap"
        )

    def test_unreserved_entity_draft_is_an_error(self) -> None:
        self.fixture.write_yaml(
            "research/entity-drafts/P-0003.yaml",
            {"schema_version": 1, "id": "P-0003"},
        )
        result = self.fixture.validate()
        self.assert_issue(result, "error", "draft identifier P-0003 is not reserved")

    def test_entity_draft_id_must_match_filename(self) -> None:
        self.fixture.ledger["reserved_ids"]["people"] = ["P-0003"]
        self.fixture.write_yaml(
            "research/entity-drafts/P-0003.yaml",
            {"schema_version": 1, "id": "P-9999"},
        )
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "draft ID must match filename P-0003")

    def test_source_id_in_two_category_directories_is_a_duplicate(self) -> None:
        # A reclassification that copies instead of moving leaves one ID in two files.
        self.fixture.write_yaml(
            "data/sources/parish/CIV-0001.yaml",
            self.fixture.documents["sources"]["CIV-0001"],
        )
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "duplicate entity ID also used by data/sources/civil/CIV-0001.yaml",
        )

    def move_source_to_parish_directory(self) -> None:
        civil = self.fixture.root / "data/sources/civil/CIV-0001.yaml"
        parish = self.fixture.root / "data/sources/parish/CIV-0001.yaml"
        parish.parent.mkdir(parents=True, exist_ok=True)
        civil.rename(parish)

    def test_reclassified_source_keeps_its_id_and_ledger_number(self) -> None:
        # Reclassifying moves the file but never changes the ID; its number stays
        # allocated in the CIV sequence, so CIV-0002 leaves no gap.
        self.fixture.ledger["reserved_ids"]["civil"] = ["CIV-0002"]
        self.fixture.rewrite()
        self.move_source_to_parish_directory()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)
        self.assertEqual((), result.warnings)

    def test_reclassified_source_id_cannot_also_be_reserved(self) -> None:
        self.fixture.ledger["reserved_ids"]["civil"] = ["CIV-0001"]
        self.fixture.rewrite()
        self.move_source_to_parish_directory()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "current and reserved identifiers overlap")

    def test_invalid_calendar_date_is_an_error(self) -> None:
        event = self.fixture.documents["events"]["E-0001"]
        event["date"] = {"kind": "exact", "value": "1900-02-30"}
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "invalid exact calendar date")

    def test_missing_required_source_field_is_an_error(self) -> None:
        del self.fixture.documents["sources"]["CIV-0001"]["abstract"]
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "'abstract' is a required property")

    def test_zero_identifier_is_an_error(self) -> None:
        self.fixture.documents["people"]["P-0001"]["id"] = "P-0000"
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "does not match")

    def test_duplicate_yaml_key_is_an_error(self) -> None:
        path = self.fixture.root / "data/people/P-0001.yaml"
        path.write_text(
            "id: P-0001\n"
            "id: P-0001\n"
            "preferred_name: Example Parent\n",
            encoding="utf-8",
        )
        result = self.fixture.validate()
        self.assert_issue(result, "error", "invalid YAML")

    def test_source_for_living_person_must_be_private(self) -> None:
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        self.fixture.documents["sources"]["CIV-0001"]["private"] = False
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "must be private")

    def test_parent_relationship_source_for_living_person_must_be_private(
        self,
    ) -> None:
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        source = copy.deepcopy(self.fixture.documents["sources"]["CIV-0001"])
        source["id"] = "CIV-0002"
        source["title"] = "Non-private relationship fixture"
        source["linked_people"] = []
        source["linked_events"] = []
        source["private"] = False
        self.fixture.documents["sources"]["CIV-0002"] = source
        relationship = self.fixture.documents["families"]["F-0001"]["children"][0][
            "parent_relationships"
        ][0]
        relationship["source_ids"].append("CIV-0002")
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result, "error", "source concerning living person P-0001 must be private"
        )

    def test_record_held_privately_is_a_citation_stub(self) -> None:
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["held_privately"] = True
        source["withhold_from_site"] = True
        source["transcription"] = "Synthetic text."
        source["event_date"] = {"value": "1900-01-01", "precision": "exact"}
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "keeps transcription in the private store")
        self.assert_issue(result, "error", "keeps event_date in the private store")

    def test_record_naming_a_living_person_may_keep_its_transcription(self) -> None:
        # Naming a living person (an informant, a declarant) does not make a
        # deceased person's record private; only the living person's details are withheld.
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        self.fixture.documents["sources"]["CIV-0001"]["transcription"] = "Synthetic text."
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertFalse(
            [issue for issue in result.issues if "private store" in issue.message],
            [issue.render() for issue in result.issues],
        )

    def test_living_record_scan_must_be_in_private_store(self) -> None:
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        evidence_path = self.fixture.root / "evidence/civil/example.txt"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(b"synthetic fixture")
        self.fixture.documents["sources"]["CIV-0001"]["digital_file"] = {
            "path": "evidence/civil/example.txt",
            "sha256": hashlib.sha256(b"synthetic fixture").hexdigest(),
        }
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "must be in the private store")

    def test_absent_private_store_scan_is_not_an_error(self) -> None:
        # CI and other clones have no private store; its files are skipped there.
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["digital_file"] = {"path": "private/evidence/civil/absent.pdf", "sha256": "0" * 64}
        source["withhold_from_site"] = True
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertFalse(
            [issue for issue in result.issues if "absent.pdf" in issue.message],
            [issue.render() for issue in result.issues],
        )

    def test_missing_file_in_a_present_private_store_is_an_error(self) -> None:
        (self.fixture.root / "private").mkdir()
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["digital_file"] = {"path": "private/evidence/civil/absent.pdf", "sha256": "0" * 64}
        source["withhold_from_site"] = True
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "evidence file does not exist: private/evidence/civil/absent.pdf")

    def test_present_private_store_scan_is_checksum_verified(self) -> None:
        private_file = self.fixture.root / "private/evidence/civil/present.txt"
        private_file.parent.mkdir(parents=True)
        private_file.write_bytes(b"synthetic fixture")
        source = self.fixture.documents["sources"]["CIV-0001"]
        source["digital_file"] = {"path": "private/evidence/civil/present.txt", "sha256": "0" * 64}
        source["withhold_from_site"] = True
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "checksum does not match private/evidence/civil/present.txt")

    def test_private_store_scan_requires_withholding_from_site(self) -> None:
        self.fixture.documents["sources"]["CIV-0001"]["digital_file"] = {
            "path": "private/evidence/civil/absent.pdf",
            "sha256": "0" * 64,
        }
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "must be withheld from the site")

    def test_record_held_privately_must_be_withheld_from_site(self) -> None:
        self.fixture.documents["sources"]["CIV-0001"]["held_privately"] = True
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "a record held privately must be withheld from the site")

    def test_source_cited_for_a_living_person_needs_a_private_store_scan(self) -> None:
        # CIV-0002 does not list P-0001 in linked_people, but P-0001's parent
        # relationship cites it, so its scan shows a living person's details.
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        evidence_path = self.fixture.root / "evidence/civil/example.txt"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(b"synthetic fixture")
        source = copy.deepcopy(self.fixture.documents["sources"]["CIV-0001"])
        source["id"] = "CIV-0002"
        source["linked_people"] = []
        source["linked_events"] = []
        source["digital_file"] = {
            "path": "evidence/civil/example.txt",
            "sha256": hashlib.sha256(b"synthetic fixture").hexdigest(),
        }
        self.fixture.documents["sources"]["CIV-0002"] = source
        relationship = self.fixture.documents["families"]["F-0001"]["children"][0][
            "parent_relationships"
        ][0]
        relationship["source_ids"].append("CIV-0002")
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "concerning living person P-0001 must be in the private store, "
            "not evidence/civil/example.txt",
        )

    def fan_document(self, scan_path: str) -> dict[str, Any]:
        return {
            "schema_version": 1,
            "id": "FAN-0001",
            "title": "Example witness record",
            "record_type": "notarial deed",
            "record_category": "notarial",
            "usage": "context",
            "repository": {"name": "Example notary"},
            "access_date": "2026-07-28",
            "language": "Portuguese",
            "transcription": "Synthetic text.",
            "abstract": "Synthetic fixture used only for validator tests.",
            "digital_file": {
                "path": scan_path,
                "sha256": hashlib.sha256(b"synthetic fixture").hexdigest(),
            },
            "participants": [{"person_id": "P-0001", "role": "witness"}],
            "private": False,
        }

    def test_fan_record_naming_a_living_person_needs_a_private_store_scan(self) -> None:
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        evidence_path = self.fixture.root / "evidence/fan/example.txt"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(b"synthetic fixture")
        self.fixture.documents["fan"] = {
            "FAN-0001": self.fan_document("evidence/fan/example.txt")
        }
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(
            result,
            "error",
            "concerning living person P-0001 must be in the private store, "
            "not evidence/fan/example.txt",
        )

    def test_fan_record_naming_a_living_person_may_hold_its_scan_privately(self) -> None:
        self.fixture.documents["people"]["P-0001"]["privacy"] = "living"
        fan = self.fan_document("private/evidence/fan/absent.txt")
        fan["withhold_from_site"] = True
        self.fixture.documents["fan"] = {"FAN-0001": fan}
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors, [issue.render() for issue in result.errors])

    def test_url_must_use_http_or_https(self) -> None:
        self.fixture.documents["sources"]["CIV-0001"]["repository"]["url"] = (
            "javascript:alert(1)"
        )
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "does not match '^https?://")

    def test_https_url_is_accepted(self) -> None:
        self.fixture.documents["sources"]["CIV-0001"]["repository"]["url"] = (
            "https://example.invalid/record/1"
        )
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assertEqual((), result.errors)

    def test_evidence_checksum_mismatch_is_an_error(self) -> None:
        evidence_path = self.fixture.root / "evidence/civil/example.txt"
        evidence_path.parent.mkdir(parents=True)
        evidence_path.write_bytes(b"private test fixture")
        self.fixture.documents["sources"]["CIV-0001"]["digital_file"] = {
            "path": "evidence/civil/example.txt",
            "sha256": "0" * 64,
        }
        self.fixture.rewrite()
        result = self.fixture.validate()
        self.assert_issue(result, "error", "checksum does not match")


if __name__ == "__main__":
    unittest.main()
