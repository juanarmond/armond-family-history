"""Shared validation types, YAML loading and file helpers."""

from __future__ import annotations

import hashlib
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any, Iterable, Iterator, Mapping

import yaml

from .identifiers import ENTITY_CONFIGS

if TYPE_CHECKING:
    from jsonschema import Draft202012Validator


@dataclass(frozen=True)
class Issue:
    severity: str
    location: str
    message: str

    def render(self) -> str:
        return f"{self.severity.upper():7} {self.location}: {self.message}"


@dataclass(frozen=True)
class LoadedEntity:
    kind: str
    path: Path
    data: dict[str, Any]
    location: str  # display_path(path, root), computed once when loaded

    @property
    def identifier(self) -> str | None:
        value = self.data.get("id")
        return value if isinstance(value, str) else None


@dataclass(frozen=True)
class ValidationResult:
    issues: tuple[Issue, ...]
    entity_count: int

    @property
    def errors(self) -> tuple[Issue, ...]:
        return tuple(issue for issue in self.issues if issue.severity == "error")

    @property
    def warnings(self) -> tuple[Issue, ...]:
        return tuple(issue for issue in self.issues if issue.severity == "warning")


# libyaml's C parser when PyYAML was built with it (about 12x faster than the pure-Python
# parser on this repository's data, same results); the pure-Python one otherwise.
SAFE_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
SAFE_DUMPER = getattr(yaml, "CSafeDumper", yaml.SafeDumper)


def safe_load(stream: Any) -> Any:
    """`yaml.safe_load` on the fastest safe loader available. It accepts duplicate
    keys, as `yaml.safe_load` does; use `load_yaml` to reject them."""
    return yaml.load(stream, Loader=SAFE_LOADER)


class UniqueKeyLoader(SAFE_LOADER):
    """Safe YAML loader that rejects silently overwritten mapping keys."""


def _construct_unique_mapping(
    loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False
) -> dict[Any, Any]:
    loader.flatten_mapping(node)
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"found duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


def load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.load(handle, Loader=UniqueKeyLoader)


def load_entity_dir(directory: Path, recursive: bool = False) -> dict[str, dict[str, Any]]:
    """Every YAML mapping with a string `id` in `directory` (its subfolders too when
    `recursive`), keyed by id, in path order. A missing directory is empty."""
    if not directory.is_dir():
        return {}
    paths = directory.rglob("*.yaml") if recursive else directory.glob("*.yaml")
    store: dict[str, dict[str, Any]] = {}
    for path in sorted(paths):
        data = load_yaml(path)
        if isinstance(data, dict) and isinstance(data.get("id"), str):
            store[data["id"]] = data
    return store


def load_entities(data_root: Path) -> dict[str, dict[str, dict[str, Any]]]:
    """Every entity under `data_root`, by ENTITY_CONFIGS kind, then by id."""
    return {
        kind: load_entity_dir(data_root / config.directory)
        for kind, config in ENTITY_CONFIGS.items()
    }


def evidence_file_records(record: Mapping[str, Any]) -> list[dict[str, Any]]:
    """A source or FAN record's `digital_file` and `additional_pages` file records."""
    digital_file = record.get("digital_file")
    files = [digital_file] if isinstance(digital_file, dict) else []
    pages = record.get("additional_pages")
    if isinstance(pages, list):
        files += [page for page in pages if isinstance(page, dict)]
    return files


# ---------- Publication privacy (one owner for every public surface) ----------


def is_living(person: Mapping[str, Any]) -> bool:
    """The publication rule, fail-closed: anyone not recorded as deceased is treated
    as living (an `unknown` or missing privacy never publishes)."""
    return person.get("privacy") != "deceased"


def is_declared_living(person: Mapping[str, Any]) -> bool:
    """The narrower validation rule: only a person recorded as `living`."""
    return person.get("privacy") == "living"


def living_ids(people: Mapping[str, Mapping[str, Any]]) -> set[str]:
    """Ids of everyone `is_living` treats as living."""
    return {person_id for person_id, person in people.items() if is_living(person)}


def is_withheld(record: Mapping[str, Any]) -> bool:
    """A record kept off the public evidence layer: `withhold_from_site`, or held in
    the private store (`held_privately`), whatever its other flags say."""
    return record.get("withhold_from_site") is True or record.get("held_privately") is True


def is_rejected_child(child: Mapping[str, Any]) -> bool:
    """Whether every parent link of a family's child entry is rejected.

    Such an entry stays in the data as history, but the viewer, the assistant's knowledge
    base, the GEDCOM export and the audits treat it as no child of that family.
    """
    links = child.get("parent_relationships") or []
    return bool(links) and all(link.get("status") == "rejected" for link in links)


def display_path(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path)


def json_path(parts: Iterable[Any]) -> str:
    rendered = "$"
    for part in parts:
        if isinstance(part, int):
            rendered += f"[{part}]"
        else:
            rendered += f".{part}"
    return rendered


def walk(
    value: Any, path: tuple[Any, ...] = ()
) -> Iterator[tuple[Any, tuple[Any, ...]]]:
    """Every node of a parsed YAML document with its path, each before its children."""
    yield value, path
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, path + (key,))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, path + (index,))


def schema_issues(
    validator: Draft202012Validator, document: Any, location: str
) -> list[Issue]:
    """One error per schema violation in `document`, at `location:<JSON path>`."""
    errors = sorted(
        validator.iter_errors(document),
        key=lambda error: tuple(str(part) for part in error.absolute_path),
    )
    return [
        Issue("error", f"{location}:{json_path(error.absolute_path)}", error.message)
        for error in errors
    ]


def load_ledger(
    path: Path, location: str, issues: list[Issue], *, missing: str, not_mapping: str
) -> dict[str, Any] | None:
    """A ledger file's YAML mapping, or None once it is reported as missing
    (`missing`), invalid YAML or not a mapping (`not_mapping`)."""
    try:
        document = load_yaml(path)
    except FileNotFoundError:
        issues.append(Issue("error", location, missing))
        return None
    except (OSError, yaml.YAMLError) as exc:
        issues.append(Issue("error", location, f"invalid YAML: {exc}"))
        return None
    if not isinstance(document, dict):
        issues.append(Issue("error", location, not_mapping))
        return None
    return document


PRIVATE_STORE_PREFIX = "private/"


def is_private_store_path(relative_path: object) -> bool:
    """True for files held in the gitignored private store (owner decision,
    2026-10-11)."""
    return isinstance(relative_path, str) and relative_path.startswith(PRIVATE_STORE_PREFIX)


def private_store_absent(root: Path, relative_path: object) -> bool:
    """True when a private-store file cannot be checked because this checkout has
    no private store at all (CI, another clone). Where the store is present, a
    missing file is an error like any other."""
    return is_private_store_path(relative_path) and not (root / PRIVATE_STORE_PREFIX).is_dir()


def sha256_file(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def check_repository_file(
    root: Path,
    relative_path: str,
    expected_hash: object,
    location: str,
    issues: list[Issue],
    *,
    path_noun: str,
    file_noun: str,
    digests: dict[Path, str],
) -> Path | None:
    """Check a file a record references: inside the repository, present (unless it
    is in a private store this checkout lacks) and, when `expected_hash` is a
    string, matching it. Issues go to `location`.path / .sha256 and read
    "<path_noun> path escapes ..." and "<file_noun> file does not exist ...".
    `digests` memoises SHA-256 by resolved path across calls. Returns the resolved
    path, or None when it escapes the repository."""
    candidate = (root / relative_path).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        issues.append(
            Issue("error", f"{location}.path", f"{path_noun} path escapes the repository")
        )
        return None
    if not candidate.is_file():
        if not private_store_absent(root, relative_path):
            issues.append(
                Issue(
                    "error",
                    f"{location}.path",
                    f"{file_noun} file does not exist: {relative_path}",
                )
            )
    elif isinstance(expected_hash, str):
        if candidate not in digests:
            digests[candidate] = sha256_file(candidate)
        if digests[candidate] != expected_hash:
            issues.append(
                Issue("error", f"{location}.sha256", f"checksum does not match {relative_path}")
            )
    return candidate


def atomic_write(path: Path, content: str | bytes) -> None:
    """Replace `path` with `content` atomically and durably (temporary file in the
    same directory, fsync, os.replace), keeping an existing file's permissions."""
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(
        dir=path.parent,
        prefix=f".{path.name}.",
        suffix=".tmp",
    )
    temporary_path = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(content.encode("utf-8") if isinstance(content, str) else content)
            handle.flush()
            os.fsync(handle.fileno())
        if path.exists():
            os.chmod(temporary_path, path.stat().st_mode & 0o777)
        os.replace(temporary_path, path)
    finally:
        temporary_path.unlink(missing_ok=True)
