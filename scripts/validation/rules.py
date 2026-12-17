"""Cross-entity genealogy, evidence, chronology and privacy rules."""

from __future__ import annotations

import calendar
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping

from .model import (
    Issue,
    LoadedEntity,
    display_path,
    is_private_store_path,
    json_path,
    private_store_absent,
    sha256_file,
)
from .identifiers import SOURCE_KINDS
from .references import iter_references


PRIMARY_INFORMATION_QUALITIES = {"primary", "mixed"}
ASSERTIVE_EVIDENCE_TYPES = {"direct", "indirect"}
LEAD_ONLY_CATEGORIES = {"collaborative_tree"}
WEAK_STANDALONE_CATEGORIES = {"collaborative_tree", "family_recollection"}
# An original record, or a certified copy that faithfully reproduces an
# official record, may support a confirmed conclusion. Authored narratives
# (family recollection, published genealogies) never can.
CONFIRMING_SOURCE_FORMS = {"original", "derivative"}
POSTHUMOUS_BIRTH_ALLOWANCE = timedelta(days=310)
MINIMUM_PARENT_AGE = timedelta(days=8 * 365)


@dataclass(frozen=True)
class DateInterval:
    earliest: date
    latest: date


def iter_status_claims(
    value: Any, path: tuple[Any, ...] = ()
) -> Iterator[tuple[str, list[str], tuple[Any, ...]]]:
    if isinstance(value, dict):
        status = value.get("status")
        source_ids = value.get("source_ids")
        if isinstance(status, str):
            cited_ids = (
                [
                    identifier
                    for identifier in source_ids
                    if isinstance(identifier, str)
                ]
                if isinstance(source_ids, list)
                else []
            )
            yield status, cited_ids, path
        for key, child in value.items():
            yield from iter_status_claims(child, path + (key,))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from iter_status_claims(child, path + (index,))


def _merged_sources(
    entities: Mapping[str, Mapping[str, LoadedEntity]],
) -> dict[str, LoadedEntity]:
    merged: dict[str, LoadedEntity] = {}
    for kind in SOURCE_KINDS:
        merged.update(entities[kind])
    return merged


def validate_evidence_statuses(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    sources = _merged_sources(entities)
    source_data = {
        identifier: entity.data for identifier, entity in sources.items()
    }

    for source_id, source in source_data.items():
        location = display_path(sources[source_id].path, root)
        if (
            source.get("record_category") in LEAD_ONLY_CATEGORIES
            and source.get("usage") != "lead_only"
        ):
            issues.append(
                Issue(
                    "error",
                    f"{location}:$.usage",
                    "collaborative trees must use usage 'lead_only'",
                )
            )

    for kind_entities in entities.values():
        for entity in kind_entities.values():
            location = display_path(entity.path, root)
            for status, source_ids, path in iter_status_claims(entity.data):
                cited = [
                    source_data[source_id]
                    for source_id in source_ids
                    if source_id in source_data
                ]
                if status == "confirmed":
                    # An original record or a certified copy of an official
                    # record may confirm; the primary-information and direct
                    # evidence gates, plus the weak-category exclusion, keep
                    # family recollection and collaborative trees from ever
                    # confirming a conclusion.
                    direct_primary = any(
                        source.get("usage") == "evidence"
                        and source.get("source_form") in CONFIRMING_SOURCE_FORMS
                        and source.get("record_category")
                        not in WEAK_STANDALONE_CATEGORIES
                        and source.get("information_quality")
                        in PRIMARY_INFORMATION_QUALITIES
                        and source.get("evidence_type") == "direct"
                        for source in cited
                    )
                    indirect_primaries = {
                        source_id
                        for source_id in source_ids
                        if source_id in source_data
                        and source_data[source_id].get("usage") == "evidence"
                        and source_data[source_id].get("source_form")
                        in CONFIRMING_SOURCE_FORMS
                        and source_data[source_id].get("record_category")
                        not in WEAK_STANDALONE_CATEGORIES
                        and source_data[source_id].get("information_quality")
                        in PRIMARY_INFORMATION_QUALITIES
                        and source_data[source_id].get("evidence_type") == "indirect"
                    }
                    if not direct_primary and len(indirect_primaries) < 2:
                        issues.append(
                            Issue(
                                "error",
                                f"{location}:{json_path(path)}",
                                "confirmed conclusion requires direct primary "
                                "information from an original or certified "
                                "official record, or at least two such records "
                                "providing indirect primary information",
                            )
                        )
                elif status == "strong-evidence":
                    # Strong evidence rests on records. A published genealogy or
                    # other authored narrative may corroborate one, but alone —
                    # like a tree or a recollection — it supports a hypothesis.
                    qualifies = any(
                        source.get("usage") == "evidence"
                        and source.get("source_form") in CONFIRMING_SOURCE_FORMS
                        and source.get("record_category")
                        not in WEAK_STANDALONE_CATEGORIES
                        and source.get("evidence_type")
                        in ASSERTIVE_EVIDENCE_TYPES
                        for source in cited
                    )
                    if not qualifies:
                        issues.append(
                            Issue(
                                "error",
                                f"{location}:{json_path(path)}",
                                "strong-evidence conclusion is supported only by "
                                "lead, recollection or published-narrative sources "
                                "(it needs at least one original or derivative record)",
                            )
                        )


def date_interval(value: Any) -> DateInterval | None:
    if not isinstance(value, dict):
        return None
    kind = value.get("kind")
    try:
        if kind == "exact" and isinstance(value.get("value"), str):
            parsed = date.fromisoformat(value["value"])
            return DateInterval(parsed, parsed)
        if kind == "month":
            year = value.get("year")
            month = value.get("month")
            if isinstance(year, int) and isinstance(month, int):
                last_day = calendar.monthrange(year, month)[1]
                return DateInterval(date(year, month, 1), date(year, month, last_day))
        if kind == "year" and isinstance(value.get("year"), int):
            year = value["year"]
            return DateInterval(date(year, 1, 1), date(year, 12, 31))
        earliest = value.get("earliest")
        latest = value.get("latest")
        if isinstance(earliest, int) and isinstance(latest, int) and earliest <= latest:
            return DateInterval(date(earliest, 1, 1), date(latest, 12, 31))
    except (ValueError, OverflowError):
        return None
    return None


def iter_date_objects(
    value: Any, path: tuple[Any, ...] = ()
) -> Iterator[tuple[dict[str, Any], tuple[Any, ...]]]:
    if isinstance(value, dict):
        if "kind" in value and (
            "value" in value
            or "year" in value
            or "text" in value
            or "earliest" in value
        ):
            yield value, path
        for key, child in value.items():
            yield from iter_date_objects(child, path + (key,))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from iter_date_objects(child, path + (index,))


def validate_date_ranges(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    for kind_entities in entities.values():
        for entity in kind_entities.values():
            location = display_path(entity.path, root)
            for value, path in iter_date_objects(entity.data):
                if value.get("kind") == "exact" and isinstance(
                    value.get("value"), str
                ):
                    try:
                        date.fromisoformat(value["value"])
                    except ValueError:
                        issues.append(
                            Issue(
                                "error",
                                f"{location}:{json_path(path)}",
                                f"invalid exact calendar date {value['value']!r}",
                            )
                        )
                earliest = value.get("earliest")
                latest = value.get("latest")
                if (
                    isinstance(earliest, int)
                    and isinstance(latest, int)
                    and earliest > latest
                ):
                    issues.append(
                        Issue(
                            "error",
                            f"{location}:{json_path(path)}",
                            "earliest year is later than latest year",
                        )
                    )


def merge_intervals(intervals: Iterable[DateInterval]) -> DateInterval | None:
    values = list(intervals)
    if not values:
        return None
    return DateInterval(
        min(interval.earliest for interval in values),
        max(interval.latest for interval in values),
    )


# A baptism bounds a birth from above (the child was born on or before it), as a burial bounds
# a death. A person with no proven birth or death event is checked against those bounds, so the
# chronology rules still see someone whose earliest record is a baptism or a burial.
VITAL_BOUNDS = {"baptism": "birth", "burial": "death"}


def vital_intervals(
    entities: Mapping[str, Mapping[str, LoadedEntity]],
) -> tuple[dict[str, DateInterval], dict[str, DateInterval]]:
    found: dict[str, dict[str, list[DateInterval]]] = {
        kind: defaultdict(list) for kind in ("birth", "death", *VITAL_BOUNDS)
    }
    for event in entities["events"].values():
        data = event.data
        if data.get("status") not in {"confirmed", "strong-evidence"}:
            continue
        event_type = data.get("event_type")
        if event_type not in found:
            continue
        interval = date_interval(data.get("date"))
        if interval is None:
            continue
        principals = [
            participant.get("person_id")
            for participant in data.get("participants", [])
            if isinstance(participant, dict)
            and participant.get("role") == "principal"
            and isinstance(participant.get("person_id"), str)
        ]
        if len(principals) != 1:
            continue
        found[event_type][principals[0]].append(interval)

    def resolve(kind: str) -> dict[str, DateInterval]:
        resolved = {
            person_id: interval
            for person_id, values in found[kind].items()
            if (interval := merge_intervals(values)) is not None
        }
        for bound, bounded in VITAL_BOUNDS.items():
            if bounded != kind:
                continue
            for person_id, values in found[bound].items():
                interval = merge_intervals(values)
                if person_id not in resolved and interval is not None:
                    # Only the upper bound is known: no earlier limit on the birth or death.
                    resolved[person_id] = DateInterval(date.min, interval.latest)
        return resolved

    return resolve("birth"), resolve("death")


def validate_event_principals(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    for event in entities["events"].values():
        if event.data.get("event_type") not in {"birth", "death"}:
            continue
        principals = [
            participant
            for participant in event.data.get("participants", [])
            if isinstance(participant, dict) and participant.get("role") == "principal"
        ]
        if len(principals) != 1:
            issues.append(
                Issue(
                    "error",
                    f"{display_path(event.path, root)}:$.participants",
                    "birth and death events require exactly one principal",
                )
            )


def validate_family_structure_and_chronology(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    births, deaths = vital_intervals(entities)

    for family in entities["families"].values():
        location = display_path(family.path, root)
        partners = [
            partner.get("person_id")
            for partner in family.data.get("partners", [])
            if isinstance(partner, dict) and isinstance(partner.get("person_id"), str)
        ]
        partner_set = set(partners)
        if len(partners) != len(partner_set):
            issues.append(
                Issue("error", f"{location}:$.partners", "partner IDs must be distinct")
            )
        if len(partners) == 1 and "partner_relationship" in family.data:
            issues.append(
                Issue(
                    "error",
                    f"{location}:$.partner_relationship",
                    "a partner relationship requires two partners",
                )
            )

        for index, child in enumerate(family.data.get("children", [])):
            if not isinstance(child, dict):
                continue
            child_id = child.get("person_id")
            parent_relationships = child.get("parent_relationships", [])
            child_location = f"{location}:$.children[{index}]"
            parent_ids = (
                [
                    relationship.get("parent_id")
                    for relationship in parent_relationships
                    if isinstance(relationship, dict)
                    and isinstance(relationship.get("parent_id"), str)
                ]
                if isinstance(parent_relationships, list)
                else []
            )
            if len(parent_ids) != len(set(parent_ids)):
                issues.append(
                    Issue(
                        "error",
                        f"{child_location}.parent_relationships",
                        "parent IDs must be distinct for each child",
                    )
                )
            missing_partners = [
                identifier
                for identifier in parent_ids
                if identifier not in partner_set
            ]
            if missing_partners:
                issues.append(
                    Issue(
                        "error",
                        f"{child_location}.parent_relationships",
                        "parent IDs must also appear in the family's partners: "
                        + ", ".join(missing_partners),
                    )
                )
            if isinstance(child_id, str) and child_id in partner_set:
                issues.append(
                    Issue(
                        "error",
                        f"{child_location}.person_id",
                        "a person cannot be both a partner and child in one family",
                    )
                )
            if not isinstance(child_id, str):
                continue
            child_birth = births.get(child_id)
            if child_birth is None:
                continue
            for relationship in (
                parent_relationships
                if isinstance(parent_relationships, list)
                else []
            ):
                if (
                    not isinstance(relationship, dict)
                    or relationship.get("status") == "rejected"
                    or relationship.get("relationship_type") != "biological"
                ):
                    continue
                parent_id = relationship.get("parent_id")
                if not isinstance(parent_id, str):
                    continue
                parent_birth = births.get(parent_id)
                if parent_birth is not None:
                    if parent_birth.earliest >= child_birth.latest:
                        issues.append(
                            Issue(
                                "error",
                                child_location,
                                f"parent {parent_id} is born on or after child "
                                f"{child_id}",
                            )
                        )
                    elif (
                        child_birth.latest - parent_birth.earliest
                        < MINIMUM_PARENT_AGE
                    ):
                        issues.append(
                            Issue(
                                "error",
                                child_location,
                                f"parent {parent_id} is necessarily under eight "
                                f"years old at child {child_id}'s birth",
                            )
                        )
                parent_death = deaths.get(parent_id)
                if (
                    parent_death is not None
                    and parent_death.latest + POSTHUMOUS_BIRTH_ALLOWANCE
                    < child_birth.earliest
                ):
                    issues.append(
                        Issue(
                            "error",
                            child_location,
                            f"parent {parent_id} dies more than 310 days before "
                            f"child {child_id}'s earliest possible birth",
                        )
                    )


def normalise_name(value: str) -> str:
    normalised = unicodedata.normalize("NFKC", value).casefold()
    return " ".join(normalised.split())


def validate_duplicate_identities(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    births, _ = vital_intervals(entities)
    by_name: dict[str, list[LoadedEntity]] = defaultdict(list)
    for person in entities["people"].values():
        preferred_name = person.data.get("preferred_name")
        if isinstance(preferred_name, str) and preferred_name.strip():
            by_name[normalise_name(preferred_name)].append(person)

    for people in by_name.values():
        if len(people) < 2:
            continue
        for index, first in enumerate(people):
            for second in people[index + 1 :]:
                first_id = first.identifier
                second_id = second.identifier
                if first_id is None or second_id is None:
                    continue
                first_birth = births.get(first_id)
                second_birth = births.get(second_id)
                if first_birth is not None and second_birth is not None:
                    overlaps = not (
                        first_birth.latest < second_birth.earliest
                        or second_birth.latest < first_birth.earliest
                    )
                    if not overlaps:
                        continue
                    detail = " and overlapping birth dates"
                else:
                    detail = ""
                issues.append(
                    Issue(
                        "warning",
                        display_path(second.path, root),
                        f"possible duplicate identity: {first_id} and {second_id} "
                        f"share a normalised preferred name{detail}",
                    )
                )


def source_ids_used_by_person(
    person_id: str,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
) -> set[str]:
    source_ids: set[str] = set()
    person = entities["people"].get(person_id)
    if person is not None:
        source_ids.update(
            identifier
            for kind, identifier, _ in iter_references(person.data)
            if kind == "sources"
        )
    for event in entities["events"].values():
        participants = event.data.get("participants", [])
        if any(
            isinstance(participant, dict)
            and participant.get("person_id") == person_id
            for participant in participants
        ):
            source_ids.update(
                identifier
                for identifier in event.data.get("source_ids", [])
                if isinstance(identifier, str)
            )
    for family in entities["families"].values():
        partners = family.data.get("partners", [])
        if any(
            isinstance(partner, dict) and partner.get("person_id") == person_id
            for partner in partners
        ):
            relationship = family.data.get("partner_relationship", {})
            if isinstance(relationship, dict):
                source_ids.update(
                    identifier
                    for identifier in relationship.get("source_ids", [])
                    if isinstance(identifier, str)
                )
        for child in family.data.get("children", []):
            if not isinstance(child, dict):
                continue
            is_child = child.get("person_id") == person_id
            for relationship in child.get("parent_relationships", []):
                if not isinstance(relationship, dict):
                    continue
                if is_child or relationship.get("parent_id") == person_id:
                    source_ids.update(
                        identifier
                        for identifier in relationship.get("source_ids", [])
                        if isinstance(identifier, str)
                    )
    for source_id, source in _merged_sources(entities).items():
        if person_id in source.data.get("linked_people", []):
            source_ids.add(source_id)
    return source_ids


def validate_privacy(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    sources = _merged_sources(entities)
    # Living-person involvement comes from the whole citation graph, not only
    # linked_people: a source cited by a living person's event, relationship or
    # assertion concerns that person just as much as one that lists them.
    living_by_source: dict[str, set[str]] = defaultdict(set)
    for person_id, person in entities["people"].items():
        if person.data.get("privacy") != "living":
            continue
        for source_id in source_ids_used_by_person(person_id, entities):
            living_by_source[source_id].add(person_id)
            source = sources.get(source_id)
            if source is not None and source.data.get("private") is not True:
                issues.append(
                    Issue(
                        "error",
                        f"{display_path(source.path, root)}:$.private",
                        f"source concerning living person {person_id} must be private",
                    )
                )

    # The repository is public (owner decision, 2026-10-11). A living person's own
    # document is held privately: only its citation skeleton is tracked. A record that
    # merely names a living person stays, but its scan — which shows that person's
    # details — lives in the private store.
    living_ids = {
        person_id
        for person_id, person in entities["people"].items()
        if person.data.get("privacy") == "living"
    }
    held_privately_fields = (
        "transcription",
        "transcription_pt",
        "event_date",
        "event_place_text",
        "registration_date",
    )
    for source_id, source in sources.items():
        data = source.data
        location = display_path(source.path, root)
        living = sorted(
            (set(data.get("linked_people") or []) & living_ids)
            | living_by_source.get(source_id, set())
        )
        paths = _evidence_paths(data)
        held_privately = data.get("held_privately") is True
        if held_privately:
            for field in held_privately_fields:
                if field in data:
                    issues.append(
                        Issue(
                            "error",
                            f"{location}:$.{field}",
                            f"a record held privately keeps {field} in the private store, "
                            "not in the public repository",
                        )
                    )
        if living or held_privately:
            _require_private_store_scans(location, paths, living, issues)
        if data.get("withhold_from_site") is not True:
            if held_privately:
                issues.append(
                    Issue(
                        "error",
                        f"{location}:$.withhold_from_site",
                        "a record held privately must be withheld from the site",
                    )
                )
            elif any(is_private_store_path(path) for path in paths):
                issues.append(
                    Issue(
                        "error",
                        f"{location}:$.withhold_from_site",
                        "a record whose scan is held privately must be withheld from the site",
                    )
                )

    # A FAN record naming a living person shows that person's details in its scan
    # just as a source does. Involvement is read from both ends of the link: the FAN
    # entity's participants and the living person's own references.
    living_by_fan: dict[str, set[str]] = defaultdict(set)
    for person_id in living_ids:
        for kind, identifier, _ in iter_references(entities["people"][person_id].data):
            if kind == "fan":
                living_by_fan[identifier].add(person_id)
    for fan_id, fan in entities["fan"].items():
        location = display_path(fan.path, root)
        paths = _evidence_paths(fan.data)
        living = sorted(
            {
                participant.get("person_id")
                for participant in fan.data.get("participants") or []
                if isinstance(participant, dict)
                and participant.get("person_id") in living_ids
            }
            | living_by_fan.get(fan_id, set())
        )
        if living:
            _require_private_store_scans(location, paths, living, issues)
        if any(is_private_store_path(path) for path in paths) and fan.data.get(
            "withhold_from_site"
        ) is not True:
            issues.append(
                Issue(
                    "error",
                    f"{location}:$.withhold_from_site",
                    "a record whose scan is held privately must be withheld from the site",
                )
            )


def _require_private_store_scans(
    location: str, paths: list[str], living: list[str], issues: list[Issue]
) -> None:
    concerning = (
        f"concerning living person {', '.join(living)}" if living else "held privately"
    )
    for path in paths:
        if not is_private_store_path(path):
            issues.append(
                Issue(
                    "error",
                    f"{location}:$.digital_file",
                    f"the scan of a record {concerning} must be in the private store, "
                    f"not {path}",
                )
            )


def _evidence_paths(data: Mapping[str, Any]) -> list[str]:
    refs = [data.get("digital_file"), *(data.get("additional_pages") or [])]
    return [ref["path"] for ref in refs if isinstance(ref, dict) and isinstance(ref.get("path"), str)]


def validate_evidence_files(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    root_resolved = root.resolve()

    def check_one(location, rel_path, expected_hash, jsonpath):
        """Validate one evidence-file reference (path in-repo, exists, checksum). Returns its posix path or None."""
        if not isinstance(rel_path, str) or not isinstance(expected_hash, str):
            return None
        candidate = (root / rel_path).resolve()
        try:
            candidate.relative_to(root_resolved)
        except ValueError:
            issues.append(Issue("error", f"{location}:{jsonpath}.path", "evidence path escapes the repository"))
            return None
        if not candidate.is_file():
            if not private_store_absent(root, rel_path):
                issues.append(Issue("error", f"{location}:{jsonpath}.path", f"evidence file does not exist: {rel_path}"))
            return rel_path
        if sha256_file(candidate) != expected_hash:
            issues.append(Issue("error", f"{location}:{jsonpath}.sha256", f"checksum does not match {rel_path}"))
        return rel_path

    checked = list(_merged_sources(entities).values()) + list(entities["fan"].values())
    for source in checked:
        digital_file = source.data.get("digital_file")
        if not isinstance(digital_file, dict):
            continue
        location = display_path(source.path, root)
        referenced: set[str] = set()
        ref = check_one(location, digital_file.get("path"), digital_file.get("sha256"), "$.digital_file")
        if ref:
            referenced.add(ref)
        redacted = digital_file.get("redacted_derivative")
        if isinstance(redacted, str):
            referenced.add(redacted)
        pages = source.data.get("additional_pages")
        if isinstance(pages, list):
            for index, page in enumerate(pages):
                if isinstance(page, dict):
                    ref = check_one(location, page.get("path"), page.get("sha256"), f"$.additional_pages[{index}]")
                    if ref:
                        referenced.add(ref)
        # Prevention: every evidence file whose name starts with this entity's id — i.e.
        # each page of a multi-page document — must be referenced by digital_file or
        # additional_pages, so no page is ever silently dropped from the viewer again.
        entity_id = source.data.get("id")
        if isinstance(entity_id, str):
            for page_file in sorted((root / "evidence").glob(f"**/{entity_id}-*")):
                if not page_file.is_file():
                    continue
                rel = page_file.relative_to(root).as_posix()
                if rel not in referenced:
                    issues.append(
                        Issue(
                            "error",
                            f"{location}:$.additional_pages",
                            f"unreferenced page of a multi-page document — add it to additional_pages: {rel}",
                        )
                    )


def validate_place_hierarchy(
    root: Path,
    entities: Mapping[str, Mapping[str, LoadedEntity]],
    issues: list[Issue],
) -> None:
    parents = {
        place_id: place.data.get("parent_place_id")
        for place_id, place in entities["places"].items()
        if isinstance(place.data.get("parent_place_id"), str)
    }
    reported: set[tuple[str, ...]] = set()
    for start in parents:
        seen: list[str] = []
        current = start
        while current in parents:
            if current in seen:
                cycle = tuple(seen[seen.index(current) :] + [current])
                canonical = tuple(sorted(set(cycle)))
                if canonical not in reported:
                    reported.add(canonical)
                    path = entities["places"][start].path
                    issues.append(
                        Issue(
                            "error",
                            f"{display_path(path, root)}:$.parent_place_id",
                            "place hierarchy contains a cycle: "
                            + " -> ".join(cycle),
                        )
                    )
                break
            seen.append(current)
            current = parents[current]
