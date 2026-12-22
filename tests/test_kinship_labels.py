"""Kinship labels typed into profiles must agree with the modelled family graph.

AGENTS.md (Completion item 5) asks that a person's degree to the archive's owner ("Juan's
5×-great-grandfather" / "hexavô de Juan") be derived from the family_ids chain. The labels
are hand-written in English and Portuguese, so they drift: this test recomputes every
generation distance from P-0001 and checks each singular label a person carries about
themself (plural forms usually describe someone else, e.g. "her parents, tetravós de Juan").
"""
from __future__ import annotations

import collections
import glob
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OWNER = "P-0001"

# Generation distance (1 = parent) of each Portuguese term; "dodecavô" is accepted for 13.
PT_TERMS = {"avô": 2, "bisavô": 3, "trisavô": 4, "tetravô": 5, "pentavô": 6, "hexavô": 7,
            "heptavô": 8, "octavô": 9, "eneavô": 10, "decavô": 11, "undecavô": 12,
            "duodecavô": 13, "dodecavô": 13}
PT_LABEL = re.compile(r"\b(" + "|".join(sorted({t[:-1] for t in PT_TERMS}, key=len, reverse=True))
                      + r")[ôó](?=\s+de\s+Juan\b)", re.IGNORECASE)
EN_LABEL = re.compile(r"Juan's\s+(?:(\d+)×-)?(great-)?grand(?:father|mother|parent)\b")


def generations() -> dict[str, set[int]]:
    parents: dict[str, set[str]] = collections.defaultdict(set)
    for path in glob.glob(str(ROOT / "data" / "families" / "*.yaml")):
        family = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        partners = [p["person_id"] for p in family.get("partners") or []]
        for child in family.get("children") or []:
            links = child.get("parent_relationships") or []
            parents[child["person_id"]].update(
                [link["parent_id"] for link in links] if links else partners)
    found: dict[str, set[int]] = collections.defaultdict(set)
    stack, seen = [(OWNER, 0)], set()
    while stack:
        person, depth = stack.pop()
        for parent in parents.get(person, ()):
            if (parent, depth + 1) not in seen:
                seen.add((parent, depth + 1))
                found[parent].add(depth + 1)
                stack.append((parent, depth + 1))
    return found


def texts(person: dict, language: str) -> list[str]:
    key, note_key = ("profile", "text") if language == "en" else ("profile_pt", "text_pt")
    out = [person.get(key) or ""]
    out += [(note or {}).get(note_key) or "" for note in person.get("notes") or []
            if isinstance(note, dict)]
    return out


class KinshipLabelTest(unittest.TestCase):
    def test_labels_match_the_family_graph(self) -> None:
        depth = generations()
        problems = []
        for path in sorted(glob.glob(str(ROOT / "data" / "people" / "*.yaml"))):
            person = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
            actual = depth.get(person["id"], set())
            for text in texts(person, "en"):
                for match in EN_LABEL.finditer(text):
                    stated = int(match.group(1)) + 2 if match.group(1) else (3 if match.group(2) else 2)
                    if stated not in actual:
                        problems.append(f"{person['id']}: '{match.group(0)}' but the graph gives {sorted(actual)}")
            for text in texts(person, "pt"):
                for match in PT_LABEL.finditer(text):
                    stated = PT_TERMS[match.group(1).lower() + "ô"]
                    if stated not in actual:
                        problems.append(f"{person['id']}: '{match.group(0)} de Juan' but the graph gives {sorted(actual)}")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
