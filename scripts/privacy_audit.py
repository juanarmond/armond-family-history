"""Check that private strings never reach a public surface.

The repository is public (owner decision, 2026-10-11): records naming living people
are held in the gitignored private store, ``private/``. This audit reads the private
list of strings that must never be published — ``private/redaction-terms.txt``, one
per line — and searches every tracked text file, every untracked file Git does not
ignore (one ``git add`` away from being tracked) and, when built, the Pages output in
``_site/``. With ``--staged`` (the pre-commit hook) it searches instead what the commit
will record: the staged (index) content of every added, copied, modified or renamed
path, whatever the working tree holds. With ``--history`` it also counts the commits in
all of Git history that add or remove each string, which scopes a history cleanup.

It never prints a term: hits are reported as the term's line number in the private
list, with the file or commit count. Without a private store there is nothing to
check; ``--strict`` then fails rather than reporting a silent pass.
"""

from __future__ import annotations

import argparse
import codecs
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TERMS = ROOT / "private" / "redaction-terms.txt"
SITE = ROOT / "_site"
# read_text decodes this much first, so a binary file (a scan) is rejected without
# reading the rest of it.
TEXT_PROBE_BYTES = 64 * 1024


def load_terms(path: Path) -> list[tuple[int, str]]:
    terms = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        value = line.strip()
        if value and not value.startswith("#"):
            terms.append((number, value))
    return terms


def git_paths(*args: str) -> list[str]:
    output = subprocess.run(
        ["git", *args, "-z"], cwd=ROOT, capture_output=True, check=True
    ).stdout.decode("utf-8")
    return [name for name in output.split("\0") if name]


def tracked_files() -> list[Path]:
    return [ROOT / name for name in git_paths("ls-files")]


def untracked_files() -> list[Path]:
    # Untracked and not ignored: a plain `git add .` would track them.
    return [ROOT / name for name in git_paths("ls-files", "--others", "--exclude-standard")]


def staged_paths() -> list[str]:
    return git_paths("diff", "--cached", "--name-only", "--diff-filter=ACMR")


def staged_text(name: str) -> str | None:
    """The staged (index) content of a path, normalised; None when it is not text."""
    result = subprocess.run(["git", "show", f":{name}"], cwd=ROOT, capture_output=True)
    if result.returncode != 0:
        return None
    try:
        return normalise(result.stdout.decode("utf-8"))
    except UnicodeDecodeError:
        return None


def normalise(text: str) -> str:
    # Lowercase and collapse whitespace, so a phrase still matches when YAML
    # folding has wrapped it across lines.
    return " ".join(text.split()).lower()


def read_text(path: Path) -> str | None:
    """A file's normalised text; None when it is not UTF-8 text or cannot be read."""
    decoder = codecs.getincrementaldecoder("utf-8")()
    try:
        with path.open("rb") as handle:
            text = decoder.decode(handle.read(TEXT_PROBE_BYTES))
            text += decoder.decode(handle.read(), final=True)
    except (UnicodeDecodeError, OSError):
        return None
    return normalise(text)


def term_pattern(term: str) -> re.Pattern[str]:
    # Whole-token match, so a short number never matches inside a checksum.
    return re.compile(r"(?<![0-9a-z])" + re.escape(normalise(term)) + r"(?![0-9a-z])")


def scan_texts(texts, terms: list[tuple[int, str]]) -> dict[str, list[int]]:
    """Search (name, normalised text or None) pairs; return name -> matching term lines."""
    patterns = [(number, term_pattern(term)) for number, term in terms]
    hits: dict[str, list[int]] = {}
    for name, text in texts:
        if text is None:
            continue
        matched = [number for number, pattern in patterns if pattern.search(text)]
        if matched:
            hits[name] = matched
    return hits


def scan(paths: list[Path], terms: list[tuple[int, str]]) -> dict[str, list[int]]:
    return scan_texts(((path.relative_to(ROOT).as_posix(), read_text(path)) for path in paths), terms)


def scan_staged(terms: list[tuple[int, str]]) -> tuple[dict[str, list[int]], int]:
    """Search the staged content of the staged paths; return (hits, paths searched)."""
    names = staged_paths()
    return scan_texts(((name, staged_text(name)) for name in names), terms), len(names)


def history_counts(terms: list[tuple[int, str]]) -> dict[int, int]:
    counts = {}
    for number, term in terms:
        output = subprocess.run(
            ["git", "log", "--all", "--format=%H", "-S", term],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.split()
        counts[number] = len(output)
    return counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--strict", action="store_true", help="fail when there is nothing to check")
    parser.add_argument("--history", action="store_true", help="also count commits in all Git history")
    parser.add_argument(
        "--staged", action="store_true",
        help="search the staged (index) content of the staged paths, as the pre-commit hook does",
    )
    args = parser.parse_args(argv)

    if not TERMS.is_file():
        print("Privacy audit: no private store (private/redaction-terms.txt) on this machine.")
        return 1 if args.strict else 0
    terms = load_terms(TERMS)
    results: dict[str, tuple[dict[str, list[int]], int]] = {}
    if args.staged:
        results["staged changes"] = scan_staged(terms)
    else:
        surfaces = {
            "tracked files": tracked_files(),
            "untracked files (not ignored)": untracked_files(),
        }
        if SITE.is_dir():
            surfaces["built site (_site/)"] = [p for p in SITE.rglob("*") if p.is_file()]
        results = {label: (scan(paths, terms), len(paths)) for label, paths in surfaces.items()}

    failed = False
    for label, (hits, count) in results.items():
        if hits:
            failed = True
            print(f"FAIL {label}: {len(hits)} file(s) contain private strings")
            for name, numbers in sorted(hits.items()):
                print(f"  {name}: term line(s) {', '.join(map(str, numbers))}")
        else:
            print(f"ok   {label}: none of {len(terms)} private strings in {count} files")
    if args.history:
        counts = history_counts(terms)
        reachable = {number: count for number, count in counts.items() if count}
        print(f"history: {len(reachable)} of {len(terms)} private strings appear in past commits")
        for number, count in sorted(reachable.items()):
            print(f"  term line {number}: {count} commit(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
