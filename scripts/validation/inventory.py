"""Validation for the privacy-aware incoming-document inventory."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator

from .identifiers import (
    DOCUMENT_ID_PATTERN,
    DOCUMENT_PREFIX,
    format_identifier,
    merged_sources,
    parse_number,
    unaccounted_numbers,
)
from .model import (
    Issue,
    LoadedEntity,
    check_repository_file,
    display_path,
    load_ledger,
    schema_issues,
)


DOCUMENT_INVENTORY_SCHEMA = "document-inventory.schema.json"
JPEG_START_OF_FRAME_MARKERS = {
    0xC0,
    0xC1,
    0xC2,
    0xC3,
    0xC5,
    0xC6,
    0xC7,
    0xC9,
    0xCA,
    0xCB,
    0xCD,
    0xCE,
    0xCF,
}


def tiff_dimensions(content: bytes) -> tuple[int, int] | None:
    """Width and height from the first image directory of a baseline TIFF (II or MM)."""

    if len(content) < 8 or content[:4] not in {b"II*\x00", b"MM\x00*"}:
        return None
    order = "little" if content[:2] == b"II" else "big"
    offset = int.from_bytes(content[4:8], order)
    if offset + 2 > len(content):
        return None
    count = int.from_bytes(content[offset : offset + 2], order)
    found: dict[int, int] = {}
    for index in range(count):
        entry = offset + 2 + index * 12
        if entry + 12 > len(content):
            return None
        tag = int.from_bytes(content[entry : entry + 2], order)
        field_type = int.from_bytes(content[entry + 2 : entry + 4], order)
        if tag in (256, 257):
            # SHORT (3) or LONG (4), held in the value field itself.
            size = 2 if field_type == 3 else 4
            found[tag] = int.from_bytes(content[entry + 8 : entry + 8 + size], order)
    if 256 in found and 257 in found:
        return found[256], found[257]
    return None


def image_dimensions(path: Path, media_type: str) -> tuple[int, int] | None:
    """Return encoded pixel dimensions for supported preservation images."""

    content = path.read_bytes()
    if media_type == "image/png":
        if len(content) < 24 or content[:8] != b"\x89PNG\r\n\x1a\n":
            return None
        return (
            int.from_bytes(content[16:20], "big"),
            int.from_bytes(content[20:24], "big"),
        )

    if media_type == "image/tiff":
        return tiff_dimensions(content)

    if media_type not in {"image/jpeg", "image/jpg"}:
        return None
    if len(content) < 4 or content[:2] != b"\xff\xd8":
        return None

    offset = 2
    while offset + 4 <= len(content):
        while offset < len(content) and content[offset] == 0xFF:
            offset += 1
        if offset >= len(content):
            return None
        marker = content[offset]
        offset += 1
        if marker in {0x01, 0xD8, 0xD9} or 0xD0 <= marker <= 0xD7:
            continue
        if offset + 2 > len(content):
            return None
        segment_length = int.from_bytes(content[offset : offset + 2], "big")
        if segment_length < 2 or offset + segment_length > len(content):
            return None
        if marker in JPEG_START_OF_FRAME_MARKERS and segment_length >= 7:
            height = int.from_bytes(content[offset + 3 : offset + 5], "big")
            width = int.from_bytes(content[offset + 5 : offset + 7], "big")
            return width, height
        offset += segment_length
    return None


def document_entries(inventory: object) -> list[dict[str, Any]]:
    """The mapping entries of a parsed inventory's `documents` list, or none."""
    if not isinstance(inventory, dict) or not isinstance(inventory.get("documents"), list):
        return []
    return [document for document in inventory["documents"] if isinstance(document, dict)]


def file_hashes(document: Mapping[str, Any]) -> set[str]:
    """The SHA-256 of each of a document's files."""
    files = document.get("files")
    if not isinstance(files, list):
        return set()
    return {
        file_record["sha256"]
        for file_record in files
        if isinstance(file_record, dict) and isinstance(file_record.get("sha256"), str)
    }


def validate_document_inventory(
    root: Path,
    validator: Draft202012Validator | None,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
    *,
    digests: dict[Path, str] | None = None,
) -> list[dict[str, Any]]:
    """Validate data/document-inventory.yaml. Returns its document entries (none when
    it cannot be read), so later checks need not parse it again."""
    digests = {} if digests is None else digests
    path = root / "data" / "document-inventory.yaml"
    location = display_path(path, root)
    inventory = load_ledger(
        path,
        location,
        issues,
        missing="document inventory is missing",
        not_mapping="document inventory must be a YAML mapping",
    )
    if inventory is None:
        return []
    if validator is not None:
        issues.extend(schema_issues(validator, inventory, location))

    documents = inventory.get("documents")
    if not isinstance(documents, list):
        return []

    source_entities = merged_sources(entities)

    by_id: dict[str, tuple[int, dict[str, Any]]] = {}
    file_owners: dict[str, str] = {}
    hash_owners: dict[str, set[str]] = defaultdict(set)
    proposed_sources: dict[str, str] = {}
    inventory_numbers: set[int] = set()

    for index, document in enumerate(documents):
        if not isinstance(document, dict):
            continue
        document_location = f"{location}:$.documents[{index}]"
        inventory_id = document.get("inventory_id")
        if isinstance(inventory_id, str):
            number = parse_number(inventory_id, DOCUMENT_ID_PATTERN)
            if number is not None:
                inventory_numbers.add(number)
            if inventory_id in by_id:
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.inventory_id",
                        f"duplicate inventory ID {inventory_id}",
                    )
                )
            else:
                by_id[inventory_id] = (index, document)

        proposed_source_id = document.get("proposed_source_id")
        if isinstance(proposed_source_id, str):
            previous = proposed_sources.get(proposed_source_id)
            if previous is not None and previous != inventory_id:
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.proposed_source_id",
                        f"source ID {proposed_source_id} is also proposed by {previous}",
                    )
                )
            elif isinstance(inventory_id, str):
                proposed_sources[proposed_source_id] = inventory_id
            if (
                document.get("status") == "catalogued"
                and proposed_source_id not in source_entities
            ):
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.proposed_source_id",
                        f"catalogued source {proposed_source_id} does not resolve",
                    )
                )

        files = document.get("files")
        if not isinstance(files, list):
            continue
        inventory_file_keys: set[tuple[str, str]] = set()
        for file_index, file_record in enumerate(files):
            if not isinstance(file_record, dict):
                continue
            file_location = f"{document_location}.files[{file_index}]"
            relative_path = file_record.get("path")
            expected_hash = file_record.get("sha256")
            media_type = file_record.get("media_type")
            preservation = file_record.get("preservation")
            if isinstance(relative_path, str):
                previous_owner = file_owners.get(relative_path)
                if previous_owner is not None and previous_owner != inventory_id:
                    issues.append(
                        Issue(
                            "error",
                            f"{file_location}.path",
                            f"file path is already inventoried by {previous_owner}",
                        )
                    )
                elif isinstance(inventory_id, str):
                    file_owners[relative_path] = inventory_id
                candidate = check_repository_file(
                    root,
                    relative_path,
                    expected_hash,
                    file_location,
                    issues,
                    path_noun="inventory",
                    file_noun="inventoried",
                    digests=digests,
                )
                if candidate is None:
                    continue
                if (
                    candidate.is_file()
                    and isinstance(media_type, str)
                    and media_type.startswith("image/")
                    and isinstance(preservation, dict)
                ):
                    dimensions = image_dimensions(candidate, media_type)
                    expected_dimensions = (
                        preservation.get("pixel_width"),
                        preservation.get("pixel_height"),
                    )
                    if dimensions is None:
                        issues.append(
                            Issue(
                                "error",
                                f"{file_location}.media_type",
                                f"cannot read {media_type} dimensions from "
                                f"{relative_path}",
                            )
                        )
                    elif dimensions != expected_dimensions:
                        issues.append(
                            Issue(
                                "error",
                                f"{file_location}.preservation",
                                f"pixel dimensions {expected_dimensions!r} do not "
                                f"match encoded image dimensions {dimensions!r}",
                            )
                        )
            if isinstance(expected_hash, str) and isinstance(inventory_id, str):
                hash_owners[expected_hash].add(inventory_id)
            if isinstance(relative_path, str) and isinstance(expected_hash, str):
                inventory_file_keys.add((relative_path, expected_hash))

        transfer = document.get("transfer")
        if (
            isinstance(transfer, dict)
            and isinstance(transfer.get("producer_sha256"), str)
            and transfer["producer_sha256"] not in file_hashes(document)
        ):
            issues.append(
                Issue(
                    "error",
                    f"{document_location}.transfer.producer_sha256",
                    "transfer producer_sha256 matches none of this "
                    "document's files[].sha256",
                )
            )

        if (
            document.get("status") == "catalogued"
            and isinstance(proposed_source_id, str)
            and proposed_source_id in source_entities
        ):
            source = source_entities[proposed_source_id].data
            digital_file = source.get("digital_file")
            if not isinstance(digital_file, dict):
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.proposed_source_id",
                        f"catalogued source {proposed_source_id} must retain a "
                        "digital_file matching the inventory",
                    )
                )
            else:
                source_file_key = (
                    digital_file.get("path"),
                    digital_file.get("sha256"),
                )
                if source_file_key not in inventory_file_keys:
                    issues.append(
                        Issue(
                            "error",
                            f"{document_location}.files",
                            f"no inventoried path and checksum match "
                            f"{proposed_source_id}.digital_file",
                        )
                    )

        if document.get("status") in {"reviewed", "catalogued"}:
            retained = [record for record in files if isinstance(record, dict)]
            if any(not isinstance(record.get("preservation"), dict) for record in retained):
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.files",
                        "reviewed or catalogued documents require preservation "
                        "metadata for every retained file",
                    )
                )
            if any(record.get("privacy_review") != "cleared" for record in retained):
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.files",
                        "reviewed or catalogued documents require every retained "
                        "file to have privacy_review 'cleared'",
                    )
                )
            if any(
                record.get("role") in {"primary", "continuation"}
                and isinstance(record.get("preservation"), dict)
                and record["preservation"].get("resolution_status") == "working-copy"
                for record in retained
            ):
                issues.append(
                    Issue(
                        "error",
                        f"{document_location}.files",
                        "reviewed or catalogued primary files cannot be "
                        "lower-resolution working copies",
                    )
                )

    missing_numbers = unaccounted_numbers(inventory_numbers)
    if missing_numbers:
        labels = ", ".join(
            format_identifier(number, DOCUMENT_PREFIX) for number in sorted(missing_numbers)
        )
        issues.append(
            Issue(
                "error",
                f"{location}:$.documents",
                f"inventory sequence has unaccounted identifiers: {labels}",
            )
        )

    for inventory_id, (index, document) in by_id.items():
        duplicate_of = document.get("duplicate_of")
        document_location = f"{location}:$.documents[{index}]"
        if not isinstance(duplicate_of, str):
            continue
        if duplicate_of == inventory_id:
            issues.append(
                Issue(
                    "error",
                    f"{document_location}.duplicate_of",
                    "a document cannot be a duplicate of itself",
                )
            )
        elif duplicate_of not in by_id:
            issues.append(
                Issue(
                    "error",
                    f"{document_location}.duplicate_of",
                    f"duplicate target {duplicate_of} does not resolve",
                )
            )
        elif file_hashes(document).isdisjoint(file_hashes(by_id[duplicate_of][1])):
            issues.append(
                Issue(
                    "error",
                    f"{document_location}.duplicate_of",
                    f"duplicate {inventory_id} shares no file checksum with "
                    f"{duplicate_of}",
                )
            )

    for checksum, owners in hash_owners.items():
        if len(owners) < 2:
            continue
        canonical = [
            inventory_id
            for inventory_id in owners
            if by_id.get(inventory_id, (0, {}))[1].get("duplicate_of") is None
        ]
        if len(canonical) != 1:
            issues.append(
                Issue(
                    "error",
                    f"{location}:$.documents",
                    "identical checksum requires exactly one canonical document "
                    f"and explicit duplicate_of links: {', '.join(sorted(owners))}",
                )
            )

    return document_entries(inventory)
