"""Canonical entity kinds and stable identifier operations."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Mapping, TypeVar

_T = TypeVar("_T")


@dataclass(frozen=True)
class EntityConfig:
    directory: str
    singular: str
    prefix: str
    pattern: re.Pattern[str]
    schema_filename: str


def _identifier_pattern(prefix: str) -> re.Pattern[str]:
    """`PREFIX-NNNN`, never 0000."""
    return re.compile(rf"^{prefix}-(?!0000$)[0-9]{{4}}$")


def _config(
    directory: str,
    singular: str,
    prefix: str,
    schema_filename: str = "source.schema.json",
) -> EntityConfig:
    """One entity kind; its identifier pattern is `PREFIX-NNNN` (never 0000)."""
    return EntityConfig(
        directory, singular, prefix, _identifier_pattern(prefix), schema_filename
    )


ENTITY_CONFIGS: dict[str, EntityConfig] = {
    "people": _config("people", "person", "P", "person.schema.json"),
    "families": _config("families", "family", "F", "family.schema.json"),
    "events": _config("events", "event", "E", "event.schema.json"),
    "places": _config("places", "place", "PL", "place.schema.json"),
    "civil": _config("sources/civil", "civil", "CIV"),
    "government": _config("sources/government", "government", "GOV"),
    "parish": _config("sources/parish", "parish", "PAR"),
    "probate": _config("sources/probate", "probate", "PRB"),
    "newspapers": _config("sources/newspapers", "newspaper", "NWS"),
    "publications": _config("sources/publications", "publication", "PUB"),
    "family-recollection": _config(
        "sources/family-recollection", "recollection", "REC"
    ),
    "fan": _config("fan", "fan", "FAN", "fan.schema.json"),
}

# Source categories are distinct entity kinds that share source.schema.json, so the
# list is derived from ENTITY_CONFIGS. A `source_ids` reference resolves against the
# union of these kinds (`merged_sources`). Adding a new source category = add one
# `_config` line above (its own PREFIX and data/sources/<category>/ directory), a
# ledger section, a template, the viewer's SOURCE_DIR entry and the prefix in
# common.schema.json's sourceId (tests/test_schema_parity.py checks the last).
SOURCE_KINDS = tuple(
    kind
    for kind, config in ENTITY_CONFIGS.items()
    if config.schema_filename == "source.schema.json"
)

# Kinds whose records carry evidence files (digital_file / additional_pages).
EVIDENCE_KINDS = (*SOURCE_KINDS, "fan")

KINDS_BY_SINGULAR = {
    config.singular: kind for kind, config in ENTITY_CONFIGS.items()
}

# Document-inventory IDs (data/document-inventory.yaml) are not entities but follow
# the same pattern.
DOCUMENT_PREFIX = "DOC"
DOCUMENT_ID_PATTERN = _identifier_pattern(DOCUMENT_PREFIX)


def parse_number(identifier: str, pattern: re.Pattern[str]) -> int | None:
    """The NNNN of a `PREFIX-NNNN` identifier that matches `pattern`."""
    if not pattern.fullmatch(identifier):
        return None
    return int(identifier.rsplit("-", 1)[1])


def parse_identifier(identifier: str, config: EntityConfig) -> int | None:
    return parse_number(identifier, config.pattern)


def config_for_identifier(identifier: str) -> tuple[str, EntityConfig] | None:
    """The kind and EntityConfig whose pattern `identifier` matches, if any."""
    for kind, config in ENTITY_CONFIGS.items():
        if parse_identifier(identifier, config) is not None:
            return kind, config
    return None


def merged_sources(entities: Mapping[str, Mapping[str, _T]]) -> dict[str, _T]:
    """Every source category's entities in one id-keyed map."""
    merged: dict[str, _T] = {}
    for kind in SOURCE_KINDS:
        merged.update(entities.get(kind, {}))
    return merged


def unaccounted_numbers(numbers: set[int]) -> set[int]:
    """The gaps in a sequence that should run contiguously from 1 to its maximum."""
    return set(range(1, max(numbers) + 1)) - numbers if numbers else set()


def format_identifier(number: int, prefix: str) -> str:
    return f"{prefix}-{number:04d}"


def format_identifiers(numbers: Iterable[int], prefix: str) -> str:
    values = sorted(set(numbers))
    labels = [format_identifier(number, prefix) for number in values[:10]]
    if len(values) > 10:
        labels.append(f"and {len(values) - 10} more")
    return ", ".join(labels)
