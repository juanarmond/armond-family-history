"""Cross-entity reference discovery and resolution."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterator, Mapping

from .identifiers import merged_sources
from .model import Issue, LoadedEntity, json_path, walk


REFERENCE_KEYS = {
    "person_id": "people",
    "parent_id": "people",
    "linked_people": "people",
    "family_ids": "families",
    "linked_families": "families",
    "event_ids": "events",
    "linked_events": "events",
    "place_id": "places",
    "parent_place_id": "places",
    "linked_places": "places",
    "source_ids": "sources",
    "fan_id": "fan",
}


def iter_references(
    value: Any, path: tuple[Any, ...] = ()
) -> Iterator[tuple[str, str, tuple[Any, ...]]]:
    for node, node_path in walk(value, path):
        if not isinstance(node, dict):
            continue
        for key, child in node.items():
            target_kind = REFERENCE_KEYS.get(key)
            if target_kind is None:
                continue
            if isinstance(child, list):
                for index, identifier in enumerate(child):
                    if isinstance(identifier, str):
                        yield target_kind, identifier, node_path + (key, index)
            elif isinstance(child, str):
                yield target_kind, child, node_path + (key,)


def validate_references(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    targets = {**entities, "sources": merged_sources(entities)}
    for kind_entities in entities.values():
        for entity in kind_entities.values():
            for target_kind, identifier, path in iter_references(entity.data):
                if identifier not in targets[target_kind]:
                    issues.append(
                        Issue(
                            "error",
                            f"{entity.location}:{json_path(path)}",
                            f"reference {identifier!r} does not resolve",
                        )
                    )
