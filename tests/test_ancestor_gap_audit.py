"""The ancestor-gap audit reads declared omissions before its legacy phrase fallback."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from ancestor_gap_audit import classify  # noqa: E402


class ClassifyTest(unittest.TestCase):
    def test_declared_parents_omission_is_acknowledged_without_any_phrase(self) -> None:
        person = {"id": "P-9001", "notes": [{"text": "Nothing here."}],
                  "deliberate_omissions": [{"field": "parents", "reason": "off every modelled line"}]}
        self.assertEqual(classify(person), "declared")

    def test_other_declared_fields_do_not_acknowledge_parents(self) -> None:
        person = {"id": "P-9002", "deliberate_omissions": [{"field": "death", "reason": "not evidenced"}]}
        self.assertEqual(classify(person), "review")

    def test_reason_for_another_field_does_not_match_the_phrase_list(self) -> None:
        person = {"id": "P-9004",
                  "deliberate_omissions": [{"field": "death", "reason": "Death record not located."}]}
        self.assertEqual(classify(person), "review")

    def test_legacy_note_phrase_still_acknowledges(self) -> None:
        person = {"id": "P-9003", "notes": [{"text": "Parents not located in the register."}]}
        self.assertEqual(classify(person), "phrase")

    def test_portuguese_note_text_also_counts(self) -> None:
        person = {"id": "P-9005", "notes": [{"text": "Nothing.", "text_pt": "[OPEN] pais por localizar"}]}
        self.assertEqual(classify(person), "phrase")

    def test_profile_and_other_fields_do_not_acknowledge(self) -> None:
        # Generic producer tags in a profile say nothing about the parents.
        person = {"id": "P-9006", "notes": [{"text": "Baptised 1801."}],
                  "profile": "Known from a published genealogy and a collaborative tree.",
                  "profile_pt": "Conhecido de uma genealogia; [LEAD] not held.",
                  "occupations": [{"value": "farmer", "note": "only a lead"}]}
        self.assertEqual(classify(person), "review")


if __name__ == "__main__":
    unittest.main()
