"""The repository is public: guard what Git tracks (owner decision, 2026-10-11).

A living person's own document is held in the gitignored private store, and every
GEDCOM export is a local, private backup. These tests fail if either ever reaches
the index, if a record held privately still carries what belongs in the private
store, or if the scan of a record naming a living person is tracked. Fixtures
elsewhere stay synthetic; these tests read the real data only to check its shape,
never to print it.
"""

from __future__ import annotations

import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

from scripts import privacy_audit

ROOT = Path(__file__).resolve().parent.parent
STUB_FREE_FIELDS = ("transcription", "transcription_pt", "event_date", "event_place_text", "registration_date")


def tracked_paths() -> list[str] | None:
    try:
        output = subprocess.run(
            ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True
        ).stdout.decode("utf-8")
    except (OSError, subprocess.CalledProcessError):
        return None
    return [path for path in output.split("\0") if path]


class PublicSurfaceTest(unittest.TestCase):
    def setUp(self) -> None:
        paths = tracked_paths()
        if paths is None:
            self.skipTest("not a Git checkout")
        self.tracked = paths

    def test_private_store_is_never_tracked(self) -> None:
        # `private` alone would be the private repository's clone added as a gitlink.
        leaked = [path for path in self.tracked if path == "private" or path.startswith("private/")]
        self.assertEqual(leaked, [], f"private-store files are tracked: {leaked}")

    def test_gedcom_exports_are_never_tracked(self) -> None:
        exports = [
            path for path in self.tracked
            if path.startswith("export/") and path.endswith((".ged", ".gdz"))
        ]
        self.assertEqual(exports, [], f"GEDCOM backups are tracked: {exports}")

    def test_private_records_and_living_people_scans_stay_out_of_git(self) -> None:
        living = set()
        for path in (ROOT / "data" / "people").glob("*.yaml"):
            person = yaml.safe_load(path.read_text(encoding="utf-8"))
            if person.get("privacy") == "living":
                living.add(person["id"])
        tracked = set(self.tracked)
        problems: list[str] = []
        for path in sorted((ROOT / "data" / "sources").glob("*/*.yaml")):
            source = yaml.safe_load(path.read_text(encoding="utf-8"))
            held = source.get("held_privately") is True
            if held:
                problems += [f"{source['id']}: {field}" for field in STUB_FREE_FIELDS if field in source]
            if not held and not set(source.get("linked_people") or []) & living:
                continue
            for ref in [source.get("digital_file"), *(source.get("additional_pages") or [])]:
                scan = ref.get("path") if isinstance(ref, dict) else None
                if isinstance(scan, str) and (scan in tracked or not scan.startswith("private/")):
                    problems.append(f"{source['id']}: scan {scan}")
        self.assertEqual(problems, [], f"private material is tracked: {problems}")


@unittest.skipUnless(shutil.which("git"), "git is not installed")
class PrivacyAuditSurfacesTest(unittest.TestCase):
    """A throwaway Git repository with a synthetic term: the hook mode reads the index,
    the manual mode also reads untracked files that Git does not ignore."""

    TERM = "Zebulon Quixote Example"

    def setUp(self) -> None:
        # Under a pre-commit hook Git exports GIT_INDEX_FILE (an absolute lock-file path
        # for `git commit -- <paths>`); inherited, it would point the throwaway
        # repository's commands at the real commit's index and stage note.md there.
        outer_git = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
        env = mock.patch.dict(os.environ, outer_git, clear=True)
        env.start()
        self.addCleanup(env.stop)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        (self.root / "private").mkdir()
        (self.root / "private" / "redaction-terms.txt").write_text(f"# test\n{self.TERM}\n", encoding="utf-8")
        (self.root / ".gitignore").write_text("private/\nignored.txt\n", encoding="utf-8")
        saved = {name: getattr(privacy_audit, name) for name in ("ROOT", "TERMS", "SITE")}
        self.addCleanup(lambda: [setattr(privacy_audit, k, v) for k, v in saved.items()])
        privacy_audit.ROOT = self.root
        privacy_audit.TERMS = self.root / "private" / "redaction-terms.txt"
        privacy_audit.SITE = self.root / "_site"

    def git(self, *args: str) -> None:
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def audit(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = privacy_audit.main(list(args))
        return code, out.getvalue()

    def test_staged_mode_reads_the_index_not_the_working_tree(self) -> None:
        note = self.root / "note.md"
        note.write_text(f"Mentions {self.TERM}.\n", encoding="utf-8")
        self.git("add", "note.md")
        note.write_text("Cleaned in the working tree only.\n", encoding="utf-8")
        code, output = self.audit("--staged")
        self.assertEqual(code, 1, output)
        self.assertIn("note.md: term line(s) 2", output)
        self.assertNotIn(self.TERM, output)  # a term is never printed
        # Once the clean version is staged, the commit is clean.
        self.git("add", "note.md")
        self.assertEqual(self.audit("--staged")[0], 0)

    def test_manual_mode_includes_untracked_but_not_ignored_files(self) -> None:
        (self.root / "draft.md").write_text(f"{self.TERM}\n", encoding="utf-8")
        (self.root / "ignored.txt").write_text(f"{self.TERM}\n", encoding="utf-8")
        code, output = self.audit("--strict")
        self.assertEqual(code, 1, output)
        self.assertIn("draft.md: term line(s) 2", output)
        self.assertNotIn("ignored.txt", output)
        (self.root / "draft.md").unlink()
        self.assertEqual(self.audit("--strict")[0], 0)


if __name__ == "__main__":
    unittest.main()
