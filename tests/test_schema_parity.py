"""Schema identifier patterns stay in step with scripts/validation/identifiers.py.

identifiers.py owns each entity kind's prefix and pattern; schemas/common.schema.json
repeats them as $defs so JSON Schema can check identifiers. A new source category
or entity kind must update both, and these tests fail until it does.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts.validate_data import load_validators
from scripts.validation.identifiers import ENTITY_CONFIGS, EVIDENCE_KINDS, SOURCE_KINDS


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = PROJECT_ROOT / "schemas"


class CommonIdentifierPatternTest(unittest.TestCase):
    def test_id_defs_match_entity_configs(self) -> None:
        defs = json.loads(
            (SCHEMA_DIR / "common.schema.json").read_text(encoding="utf-8")
        )["$defs"]
        expected = {
            f"{config.singular}Id": config.pattern.pattern
            for kind, config in ENTITY_CONFIGS.items()
            if kind not in SOURCE_KINDS
        }
        # Every source category shares one sourceId def: the common NNNN shape
        # after an alternation of the SOURCE_KINDS prefixes.
        source_configs = [ENTITY_CONFIGS[kind] for kind in SOURCE_KINDS]
        suffixes = {
            config.pattern.pattern.removeprefix(f"^{config.prefix}")
            for config in source_configs
        }
        self.assertEqual(1, len(suffixes), "source kinds disagree on the ID shape")
        prefixes = "|".join(config.prefix for config in source_configs)
        expected["sourceId"] = f"^({prefixes}){suffixes.pop()}"

        actual = {
            name: definition["pattern"]
            for name, definition in defs.items()
            if name.endswith("Id")
        }
        self.assertEqual(expected, actual)


class TriageTargetIdsTest(unittest.TestCase):
    """target_ids takes the IDs that hold evidence: sources, FAN references, DOC entries."""

    def setUp(self) -> None:
        issues: list = []
        self.validator = load_validators(SCHEMA_DIR, PROJECT_ROOT, issues)[
            "triage_index"
        ]
        self.assertEqual([], issues)

    def target_id_errors(self, target_id: str) -> list[str]:
        entry = {
            "sha256": "0" * 64,
            "size": 1,
            "media_type": "image/jpeg",
            "producer_path": None,
            "disposition": "promoted",
            "target_ids": [target_id],
            "decided": None,
            "source": "test",
        }
        document = {"version": 1, "generated": "2026-01-01", "entries": [entry]}
        return [error.message for error in self.validator.iter_errors(document)]

    def test_every_evidence_prefix_is_accepted(self) -> None:
        prefixes = [ENTITY_CONFIGS[kind].prefix for kind in EVIDENCE_KINDS] + ["DOC"]
        for prefix in prefixes:
            with self.subTest(prefix=prefix):
                self.assertEqual([], self.target_id_errors(f"{prefix}-0001"))
                self.assertNotEqual([], self.target_id_errors(f"{prefix}-0000"))

    def test_other_entity_kinds_are_rejected(self) -> None:
        for kind, config in ENTITY_CONFIGS.items():
            if kind in EVIDENCE_KINDS:
                continue
            with self.subTest(kind=kind):
                self.assertNotEqual([], self.target_id_errors(f"{config.prefix}-0001"))


if __name__ == "__main__":
    unittest.main()
