"""Validation of the public triage index (data/triage-index.yaml, plan §11.1)."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any, Mapping

import yaml
from jsonschema import Draft202012Validator

from .identifiers import EVIDENCE_KINDS
from .inventory import document_entries
from .model import (
    Issue,
    LoadedEntity,
    display_path,
    evidence_file_records,
    load_yaml,
    schema_issues,
)

TRIAGE_INDEX_SCHEMA = "triage-index.schema.json"
HELD_DISPOSITIONS = {"promoted", "fan", "duplicate"}


def _inventory_documents(root: Path) -> list[dict[str, Any]]:
    """The inventory's document entries, or none when it is missing or malformed.

    validate_document_inventory reports a malformed inventory; the triage checks
    only need its contents, so they skip one they cannot read rather than crash.
    """
    inventory_path = root / "data" / "document-inventory.yaml"
    if not inventory_path.is_file():
        return []
    try:
        inventory = load_yaml(inventory_path)
    except (OSError, yaml.YAMLError):
        return []
    return document_entries(inventory)


def held_hashes(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    documents: list[dict[str, Any]] | None = None,
) -> dict[str, set[str]]:
    """SHA-256 → the IDs whose evidence (or inventory entry) holds that file.
    `documents` are the inventory's entries when the caller has already read them."""
    if documents is None:
        documents = _inventory_documents(root)
    held: dict[str, set[str]] = defaultdict(set)
    for kind in EVIDENCE_KINDS:
        for entity_id, entity in entities.get(kind, {}).items():
            for record in evidence_file_records(entity.data):
                if isinstance(record.get("sha256"), str):
                    held[record["sha256"]].add(entity_id)
    for document in documents:
        owner = document.get("proposed_source_id") or document.get("inventory_id")
        files = document.get("files")
        for record_file in files if isinstance(files, list) else []:
            if isinstance(record_file, dict) and isinstance(record_file.get("sha256"), str):
                held[record_file["sha256"]].add(str(owner))
    return held


def validate_triage_index(
    root: Path,
    validator: Draft202012Validator | None,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
    documents: list[dict[str, Any]] | None = None,
) -> None:
    path = root / "data" / "triage-index.yaml"
    if not path.is_file():
        return
    location = display_path(path, root)
    try:
        document = load_yaml(path)
    except Exception as exc:  # noqa: BLE001 — reported as a validation error
        issues.append(Issue("error", location, f"invalid YAML: {exc}"))
        return
    if validator is not None:
        schema_errors = schema_issues(validator, document, location)
        if schema_errors:
            issues.extend(schema_errors)
            return

    if documents is None:
        documents = _inventory_documents(root)
    known_ids = {entity_id for kind in EVIDENCE_KINDS for entity_id in entities.get(kind, {})}
    known_ids |= {d.get("inventory_id") for d in documents}
    held = held_hashes(root, entities, documents)

    seen: dict[str, int] = {}
    previous = ""
    for index, entry in enumerate(document.get("entries") or []):
        entry_location = f"{location}:$.entries[{index}]"
        digest = entry["sha256"]
        if digest < previous:
            # One canonical order keeps lookups predictable and concurrent value gates mergeable.
            issues.append(Issue("error", entry_location, "entries must be sorted by sha256 (this one sorts earlier)"))
        previous = max(previous, digest)
        if digest in seen:
            issues.append(Issue("error", entry_location, f"duplicate sha256 (also entry {seen[digest]})"))
            continue
        seen[digest] = index
        for target in entry["target_ids"]:
            if target not in known_ids:
                issues.append(Issue("error", f"{entry_location}.target_ids", f"target {target} does not exist"))
        disposition = entry["disposition"]
        if disposition == "promoted":
            if digest not in held:
                issues.append(
                    Issue("error", entry_location, "promoted, but no source, FAN or inventory file holds this SHA-256")
                )
            if not entry["target_ids"]:
                issues.append(Issue("error", f"{entry_location}.target_ids", "a promoted file must name its targets"))
            elif digest in held and not set(entry["target_ids"]) & held[digest]:
                holders = ", ".join(sorted(held[digest]))
                issues.append(
                    Issue(
                        "error",
                        f"{entry_location}.target_ids",
                        f"promoted, but no target holds this SHA-256 (it is held by {holders})",
                    )
                )
        elif digest in held and disposition not in HELD_DISPOSITIONS:
            holders = ", ".join(sorted(held[digest]))
            issues.append(
                Issue(
                    "error",
                    f"{entry_location}.disposition",
                    f"{disposition}, but the file is held as evidence by {holders}",
                )
            )
