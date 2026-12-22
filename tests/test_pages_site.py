"""Regression guard for the deployed (privacy-filtered) Pages site.

The GitHub Pages deploy does not publish the raw repo — it runs
``scripts/build_pages_site.py`` to copy a privacy-filtered subset into ``_site``.
A multi-page document is only fully viewable if EVERY referenced evidence page
(``digital_file`` + ``additional_pages``) is copied; a build that ships only the
primary scan leaves pages 2+ as broken images in the reader. These tests build the
site once into a temp dir and assert no publishable record is missing a page, that a
multi-page PDF ships its page images (iOS draws only a PDF's first page), and that
withheld records ship nothing.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import pypdfium2 as pdfium
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
# build_pages_site imports its sibling build_knowledge_base as a top-level module.
sys.path.insert(0, str(ROOT / "scripts"))

from scripts import build_pages_site  # noqa: E402
from validation.model import load_entity_dir, safe_load  # noqa: E402


def _load_dir(directory: Path) -> list[dict]:
    out = []
    for path in directory.rglob("*.yaml"):
        rec = safe_load(path.read_text(encoding="utf-8"))
        if isinstance(rec, dict) and rec.get("id"):
            out.append(rec)
    return out


def _published(rec: dict, living: set[str]) -> bool:
    linked = rec.get("linked_people") or [
        p.get("person_id") for p in (rec.get("participants") or []) if isinstance(p, dict)
    ]
    return (
        not any(pid in living for pid in linked)
        and rec.get("withhold_from_site") is not True
        and rec.get("held_privately") is not True
    )


class PagesSiteEvidenceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls._original = build_pages_site.OUTPUT
        build_pages_site.OUTPUT = Path(cls._tmp.name) / "_site"
        build_pages_site.main()
        cls.site = build_pages_site.OUTPUT
        cls.people = _load_dir(ROOT / "data" / "people")
        cls.living = {p["id"] for p in cls.people if p.get("privacy") == "living"}
        # Source and FAN records, read once for every test.
        cls.records = _load_dir(ROOT / "data" / "sources") + _load_dir(ROOT / "data" / "fan")
        # Each published entity's YAML, by id (a file is named after its id).
        cls.site_yaml = {path.stem: path for path in (cls.site / "data").rglob("*.yaml")}

    @classmethod
    def tearDownClass(cls) -> None:
        build_pages_site.OUTPUT = cls._original
        cls._tmp.cleanup()

    def published_records(self) -> list[dict]:
        """Records published with their scans: they name no living person and are not withheld."""
        return [rec for rec in self.records if _published(rec, self.living)]

    def test_publishable_multipage_documents_ship_every_page(self) -> None:
        missing: list[str] = []
        checked_pages = 0
        for rec in self.published_records():
            for ref in [rec.get("digital_file"), *(rec.get("additional_pages") or [])]:
                path = ref.get("path") if isinstance(ref, dict) else None
                if isinstance(path, str) and path.startswith("evidence/"):
                    checked_pages += 1
                    if not (self.site / path).exists():
                        missing.append(f"{rec.get('id')}: {path}")

        self.assertGreater(checked_pages, 0, "no evidence pages were checked")
        self.assertEqual(
            missing,
            [],
            "deployed Pages site is missing evidence pages (multi-page docs "
            f"would show only page 1): {missing}",
        )

    def test_multipage_pdfs_ship_their_page_images(self) -> None:
        problems: list[str] = []
        checked = 0
        for rec in self.published_records():
            site_rec = safe_load(self.site_yaml[rec["id"]].read_text(encoding="utf-8"))
            for ref in [site_rec.get("digital_file"), *(site_rec.get("additional_pages") or [])]:
                path = ref.get("path") if isinstance(ref, dict) else None
                if not isinstance(path, str) or not path.lower().endswith(".pdf"):
                    continue
                pdf = pdfium.PdfDocument(ROOT / path)
                total = len(pdf)
                pdf.close()
                listed = [spec["page"] for spec in ref.get("show_pages") or []]
                expected = listed or (list(range(1, total + 1)) if total > 1 else [])
                rendered = ref.get("rendered_pages") or []
                if [page["page"] for page in rendered] != expected:
                    problems.append(f"{rec['id']}: {path} rendered {[p['page'] for p in rendered]}, expected {expected}")
                problems += [
                    f"{rec['id']}: missing {page['path']}"
                    for page in rendered
                    if not (self.site / page["path"]).is_file()
                ]
                checked += bool(expected)
        self.assertGreater(checked, 0, "no multi-page PDF was checked")
        self.assertEqual(problems, [], f"multi-page PDFs would show only their first page on iOS: {problems}")

    def test_tiff_scans_ship_a_displayable_rendering(self) -> None:
        # Browsers cannot draw a TIFF; the site must carry a JPEG beside each published one.
        problems: list[str] = []
        for rec in self.published_records():
            site_rec = safe_load(self.site_yaml[rec["id"]].read_text(encoding="utf-8"))
            for ref in [site_rec.get("digital_file"), *(site_rec.get("additional_pages") or [])]:
                path = ref.get("path") if isinstance(ref, dict) else None
                if not isinstance(path, str) or not path.lower().endswith((".tif", ".tiff")):
                    continue
                rendered = ref.get("rendered_pages") or []
                if not rendered or not all((self.site / page["path"]).is_file() for page in rendered):
                    problems.append(f"{rec['id']}: {path}")
        self.assertEqual(problems, [], f"TIFF scans without a displayable rendering: {problems}")

    def test_no_living_person_name_or_private_path_is_published(self) -> None:
        living_names = set()
        for person in self.people:
            if person.get("privacy") != "living":
                continue
            variants = [v.get("value") for v in person.get("name_variants") or [] if isinstance(v, dict)]
            for name in [person.get("preferred_name"), *variants]:
                if isinstance(name, str) and len(name.split()) >= 2:
                    living_names.add(" ".join(name.split()).lower())
        self.assertTrue(living_names, "no living names to check")
        leaked: list[str] = []
        for path in self.site.rglob("*"):
            if not path.is_file() or path.suffix not in {".yaml", ".json", ".js", ".html"}:
                continue
            text = " ".join(path.read_text(encoding="utf-8").split()).lower()
            rel = path.relative_to(self.site).as_posix()
            if any(name in text for name in living_names):
                leaked.append(f"{rel}: a living person's name")
            if rel.startswith(("data/", "kb/")) and "private/evidence/" in text:
                leaked.append(f"{rel}: a private-store path")
        self.assertFalse((self.site / "private").exists(), "the private store was copied")
        self.assertEqual(leaked, [], f"published files leak private material: {leaked}")

    def test_data_bundle_matches_the_published_yaml(self) -> None:
        # The viewer reads every entity from data/bundle.json in one request, so the bundle must be
        # exactly the published YAML files, and the shipped loader must point at it.
        loader = (self.site / "data-loader.js").read_text(encoding="utf-8")
        self.assertIn('const DATA_BUNDLE = "./data/bundle.json";', loader)
        bundle = json.loads((self.site / "data" / "bundle.json").read_text(encoding="utf-8"))
        index = json.loads((self.site / "entity-index.json").read_text(encoding="utf-8"))
        self.assertEqual({kind: sorted(entities) for kind, entities in bundle.items()}, index)
        published = {kind: load_entity_dir(self.site / "data" / kind, recursive=True) for kind in bundle}
        self.assertEqual(published, bundle, "bundled entities differ from their published YAML")

    def test_withheld_records_ship_no_scan_or_transcription(self) -> None:
        withheld = [rec for rec in self.records if rec.get("withhold_from_site") is True]
        leaked: list[str] = []
        for rec in withheld:
            for ref in [rec.get("digital_file"), *(rec.get("additional_pages") or [])]:
                path = ref.get("path") if isinstance(ref, dict) else None
                if isinstance(path, str) and (self.site / path).exists():
                    leaked.append(f"{rec['id']}: {path}")
            published = self.site_yaml.get(rec["id"])
            if published is not None:
                data = safe_load(published.read_text(encoding="utf-8"))
                if isinstance(data, dict) and data.get("transcription"):
                    leaked.append(f"{rec['id']}: transcription")
        self.assertEqual(leaked, [], f"withheld records were published: {leaked}")


def _write_yaml(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(value, allow_unicode=True, sort_keys=False), encoding="utf-8")


class PagesSiteFailsClosedTest(unittest.TestCase):
    """A synthetic repository: privacy other than ``deceased`` counts as living, and a
    ``held_privately`` record is withheld even without ``withhold_from_site``."""

    UNSURE_NAME = "Uncertain Status Person"

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        root = Path(cls._tmp.name)
        viewer = root / "family-tree-viewer"
        viewer.mkdir()
        (viewer / "data-loader.js").write_text(
            'const DATA_ROOT = "../data";\nconst EVIDENCE_ROOT = "..";\n', encoding="utf-8"
        )
        data = root / "data"
        _write_yaml(data / "people" / "P-0001.yaml", {
            "id": "P-0001", "preferred_name": "Maria Deceased Example", "privacy": "deceased",
            "family_ids": ["F-0001", "F-0002"],
            "notes": [{"text": f"Married {cls.UNSURE_NAME}."}],
        })
        _write_yaml(data / "people" / "P-0002.yaml", {
            "id": "P-0002", "preferred_name": cls.UNSURE_NAME, "privacy": "unknown",
            "family_ids": ["F-0001"], "notes": [],
        })
        _write_yaml(data / "families" / "F-0001.yaml", {
            "id": "F-0001",
            "partners": [{"person_id": "P-0001"}, {"person_id": "P-0002"}],
            "notes": [{"text": "A note about the couple."}],
        })
        # F-0002: one kept child and one whose only parent link is rejected (history).
        for pid, name in (("P-0003", "Kept Child"), ("P-0004", "Rejected Child")):
            _write_yaml(data / "people" / f"{pid}.yaml", {
                "id": pid, "preferred_name": name, "privacy": "deceased",
                "family_ids": ["F-0002"], "notes": [],
            })
        _write_yaml(data / "families" / "F-0002.yaml", {
            "id": "F-0002",
            "partners": [{"person_id": "P-0001"}],
            "children": [
                {"person_id": pid, "parent_relationships": [{"parent_id": "P-0001", "status": status}]}
                for pid, status in (("P-0003", "strong-evidence"), ("P-0004", "rejected"))
            ],
        })
        _write_yaml(data / "events" / "E-0001.yaml", {
            "id": "E-0001", "event_type": "birth",
            "participants": [{"person_id": "P-0002", "role": "principal"}],
        })
        for sid, extra in (
            ("CIV-0001", {"linked_people": ["P-0001"], "held_privately": True}),
            ("CIV-0002", {"linked_people": ["P-0002"]}),
            ("CIV-0003", {"linked_people": ["P-0001"]}),
        ):
            scan = f"evidence/civil/{sid}.jpg"
            (root / scan).parent.mkdir(parents=True, exist_ok=True)
            (root / scan).write_bytes(b"\xff\xd8\xff\xe0 fake")
            _write_yaml(data / "sources" / "civil" / f"{sid}.yaml", {
                "id": sid, "title": f"Record {sid}", "transcription": f"Transcript {sid}",
                "digital_file": {"path": scan, "sha256": "a" * 64}, **extra,
            })

        cls._saved = {name: getattr(build_pages_site, name) for name in ("ROOT", "VIEWER", "DATA", "OUTPUT")}
        build_pages_site.ROOT = root
        build_pages_site.VIEWER = viewer
        build_pages_site.DATA = data
        build_pages_site.OUTPUT = root / "_site"
        try:
            build_pages_site.main()
        finally:
            for name, value in cls._saved.items():
                setattr(build_pages_site, name, value)
        cls.site = root / "_site"

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def _site_yaml(self, rel: str) -> dict:
        return safe_load((self.site / rel).read_text(encoding="utf-8"))

    def test_unknown_privacy_is_treated_as_living(self) -> None:
        self.assertEqual(self._site_yaml("data/people/P-0002.yaml")["preferred_name"],
                         "Private living person")
        self.assertFalse((self.site / "data/events/E-0001.yaml").exists())
        self.assertNotIn("notes", self._site_yaml("data/families/F-0001.yaml"))
        source = self._site_yaml("data/sources/civil/CIV-0002.yaml")
        self.assertNotIn("transcription", source)
        self.assertFalse((self.site / "evidence/civil/CIV-0002.jpg").exists())

    def test_held_privately_is_withheld_without_withhold_from_site(self) -> None:
        source = self._site_yaml("data/sources/civil/CIV-0001.yaml")
        self.assertNotIn("transcription", source)
        self.assertNotIn("digital_file", source)
        self.assertFalse((self.site / "evidence/civil/CIV-0001.jpg").exists())
        # The control record about the deceased person still ships in full.
        self.assertIn("transcription", self._site_yaml("data/sources/civil/CIV-0003.yaml"))
        self.assertTrue((self.site / "evidence/civil/CIV-0003.jpg").exists())

    def test_knowledge_base_drops_rejected_child_links(self) -> None:
        base = json.loads((self.site / "kb" / "knowledge-base.json").read_text(encoding="utf-8"))
        self.assertEqual(base["families"]["F-0002"]["children"], ["P-0003"])
        self.assertEqual(base["people"]["P-0004"]["family_ids"], [])
        self.assertEqual(base["people"]["P-0003"]["family_ids"], ["F-0002"])

    def test_knowledge_base_applies_the_same_rules(self) -> None:
        kb = self.site / "kb"
        self.assertFalse((kb / "P-0002.json").exists())
        self.assertFalse((kb / "CIV-0001.json").exists())
        self.assertFalse((kb / "CIV-0002.json").exists())
        self.assertTrue((kb / "CIV-0003.json").exists())
        base = json.loads((kb / "knowledge-base.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(base["sources"]), ["CIV-0003"])
        for path in self.site.rglob("*"):
            if path.suffix in {".yaml", ".json"}:
                self.assertNotIn(self.UNSURE_NAME, path.read_text(encoding="utf-8"), path.name)


class PublishedScanTest(unittest.TestCase):
    """An oversized JPEG is published as a reduced copy; anything else is published as it is."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self._saved = build_pages_site.ROOT
        build_pages_site.ROOT = self.root

    def tearDown(self) -> None:
        build_pages_site.ROOT = self._saved
        self._tmp.cleanup()

    def _jpeg(self, name: str, size: tuple[int, int], mode: str = "RGB") -> str:
        path = self.root / "evidence" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        Image.linear_gradient("L").resize(size).convert(mode).save(path, "JPEG", quality=95)
        return f"evidence/{name}"

    def test_oversized_jpeg_is_reduced_and_cached(self) -> None:
        rel = self._jpeg("big.jpg", (3000, 4200), mode="L")
        published = build_pages_site.published_scan(rel)
        self.assertNotEqual(published, self.root / rel)
        with Image.open(published) as image:
            self.assertEqual(max(image.size), build_pages_site.SCAN_MAX_SIDE)
            self.assertEqual(image.mode, "L")
        self.assertLess(published.stat().st_size, (self.root / rel).stat().st_size)
        self.assertEqual(build_pages_site.published_scan(rel), published)

    def test_small_or_unreadable_scan_is_published_as_is(self) -> None:
        small = self._jpeg("small.jpg", (1000, 1500))
        self.assertEqual(build_pages_site.published_scan(small), self.root / small)
        fake = self.root / "evidence" / "fake.jpg"
        fake.write_bytes(b"\xff\xd8\xff\xe0 fake")
        self.assertEqual(build_pages_site.published_scan("evidence/fake.jpg"), fake)

    def test_zero_padding_after_the_end_marker_is_not_published(self) -> None:
        rel = self._jpeg("padded.jpg", (1000, 1500))
        source = self.root / rel
        image_bytes = source.read_bytes()
        source.write_bytes(image_bytes + b"\0" * 4096)
        published = build_pages_site.published_scan(rel)
        self.assertEqual(published.read_bytes(), image_bytes)
        self.assertEqual(build_pages_site.published_scan(rel), published)


if __name__ == "__main__":
    unittest.main()
