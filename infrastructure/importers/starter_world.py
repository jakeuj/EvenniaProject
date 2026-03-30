"""Starter-world importer entrypoint for Phase 01."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from systems.realms.records import RealmAccessConfig
from systems.realms.runtime import ANCHOR_TAG_CATEGORY, EXIT_TAG_CATEGORY, ROOM_TAG_CATEGORY

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
SCHEMA_DIR = DATA_DIR / "schemas"

SOURCE_FILES = {
    "base_world": DATA_DIR / "base_world" / "sanguo_mainland.json",
    "theme_module": DATA_DIR / "themes" / "jinyong" / "theme-module.json",
    "realm_access": DATA_DIR / "realm_access" / "sanguo_to_jianghu_frontier.json",
}

SCHEMA_FILES = {
    "base_world": SCHEMA_DIR / "base-world.schema.json",
    "theme_module": SCHEMA_DIR / "theme-module.schema.json",
    "realm_access": SCHEMA_DIR / "realm-access.schema.json",
}

EXPECTED_ROOM_PAYLOADS = [
    DATA_DIR / "base_world" / "starter-rooms.json",
    DATA_DIR / "themes" / "jinyong" / "starter-rooms.json",
]

REQUIRED_ROOM_PACK_KEYS = ("schema_version", "type", "pack_id", "theme_id", "realm_id", "rooms")
REQUIRED_ROOM_KEYS = ("room_id", "title", "desc", "details", "tone_tags")
REQUIRED_EXIT_KEYS = ("exit_id", "from_room_id", "to_room_id", "key")
REQUIRED_ANCHOR_KEYS = ("anchor_id", "room_id", "key", "anchor_kind")

@dataclass(slots=True)
class StarterImportSummary:
    """High-level result for the Phase 01 starter importer."""

    dry_run: bool = True
    loaded_files: dict[str, str] = field(default_factory=dict)
    created: int = 0
    updated: int = 0
    skipped: int = 0
    errors: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    base_world_id: str | None = None
    theme_id: str | None = None
    realm_access_id: str | None = None

    @property
    def ok(self) -> bool:
        return not self.errors


def load_json(path: Path) -> dict[str, Any]:
    """Load a JSON object from disk."""

    return json.loads(path.read_text(encoding="utf-8"))


def _type_name(value: Any) -> str:
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    if isinstance(value, int | float):
        return "number"
    if value is None:
        return "null"
    return type(value).__name__


def _validate_value(
    value: Any, schema: dict[str, Any], path: str, errors: list[str]
) -> None:
    expected_type = schema.get("type")
    if expected_type:
        actual_type = _type_name(value)
        if actual_type != expected_type:
            errors.append(f"{path}: expected {expected_type}, got {actual_type}")
            return

    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected const {schema['const']!r}, got {value!r}")

    enum_values = schema.get("enum")
    if enum_values and value not in enum_values:
        errors.append(f"{path}: expected one of {enum_values!r}, got {value!r}")

    if isinstance(value, list):
        min_items = schema.get("minItems")
        if min_items is not None and len(value) < min_items:
            errors.append(f"{path}: expected at least {min_items} items, got {len(value)}")
        item_schema = schema.get("items")
        if item_schema:
            for index, item in enumerate(value):
                _validate_value(item, item_schema, f"{path}[{index}]", errors)

    if isinstance(value, dict):
        properties = schema.get("properties", {})
        required = schema.get("required", [])
        for key in required:
            if key not in value:
                errors.append(f"{path}: missing required key {key!r}")
        if schema.get("additionalProperties") is False:
            for key in value:
                if key not in properties:
                    errors.append(f"{path}: unexpected key {key!r}")
        for key, subschema in properties.items():
            if key in value:
                _validate_value(value[key], subschema, f"{path}.{key}", errors)


def validate_payload(payload: dict[str, Any], schema: dict[str, Any], label: str) -> list[str]:
    """Validate a payload with a small schema subset used by this project."""

    errors: list[str] = []
    _validate_value(payload, schema, label, errors)
    return errors


def validate_room_pack(payload: dict[str, Any], label: str) -> list[str]:
    """Validate the lightweight starter room-pack structure."""

    errors: list[str] = []
    for key in REQUIRED_ROOM_PACK_KEYS:
        if key not in payload:
            errors.append(f"{label}: missing required key {key!r}")

    rooms = payload.get("rooms", [])
    if not isinstance(rooms, list) or not rooms:
        errors.append(f"{label}: rooms must be a non-empty array")
    else:
        for index, room in enumerate(rooms):
            if not isinstance(room, dict):
                errors.append(f"{label}.rooms[{index}]: expected object")
                continue
            for key in REQUIRED_ROOM_KEYS:
                if key not in room:
                    errors.append(f"{label}.rooms[{index}]: missing required key {key!r}")

    exits = payload.get("exits", [])
    if exits and not isinstance(exits, list):
        errors.append(f"{label}: exits must be an array when present")
    elif isinstance(exits, list):
        for index, exit_data in enumerate(exits):
            if not isinstance(exit_data, dict):
                errors.append(f"{label}.exits[{index}]: expected object")
                continue
            for key in REQUIRED_EXIT_KEYS:
                if key not in exit_data:
                    errors.append(f"{label}.exits[{index}]: missing required key {key!r}")

    anchors = payload.get("anchors", [])
    if anchors and not isinstance(anchors, list):
        errors.append(f"{label}: anchors must be an array when present")
    elif isinstance(anchors, list):
        for index, anchor in enumerate(anchors):
            if not isinstance(anchor, dict):
                errors.append(f"{label}.anchors[{index}]: expected object")
                continue
            for key in REQUIRED_ANCHOR_KEYS:
                if key not in anchor:
                    errors.append(f"{label}.anchors[{index}]: missing required key {key!r}")

    return errors


def validate_room_pack_links(
    room_packs: dict[str, dict[str, Any]], realm_access: RealmAccessConfig
) -> list[str]:
    """Validate cross-references inside room packs."""

    errors: list[str] = []
    known_rooms: dict[str, str] = {}

    for label, pack in room_packs.items():
        for room in pack.get("rooms", []):
            room_id = room.get("room_id")
            if room_id in known_rooms:
                errors.append(
                    f"{label}: duplicate room_id {room_id!r} already defined in {known_rooms[room_id]}"
                )
            else:
                known_rooms[room_id] = label

    for label, pack in room_packs.items():
        for index, exit_data in enumerate(pack.get("exits", [])):
            from_room_id = exit_data.get("from_room_id")
            to_room_id = exit_data.get("to_room_id")
            if from_room_id not in known_rooms:
                errors.append(
                    f"{label}.exits[{index}]: unknown from_room_id {from_room_id!r}"
                )
            if to_room_id not in known_rooms:
                errors.append(
                    f"{label}.exits[{index}]: unknown to_room_id {to_room_id!r}"
                )

        for index, anchor in enumerate(pack.get("anchors", [])):
            room_id = anchor.get("room_id")
            if room_id not in known_rooms:
                errors.append(f"{label}.anchors[{index}]: unknown room_id {room_id!r}")

            access_id = anchor.get("access_id")
            if access_id and access_id != realm_access.access_id:
                errors.append(
                    f"{label}.anchors[{index}]: unknown access_id {access_id!r}; "
                    f"expected {realm_access.access_id!r}"
                )

    return errors


def load_room_packs(summary: StarterImportSummary) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Load and validate starter room packs."""

    room_packs = {
        path.relative_to(PROJECT_ROOT).as_posix(): load_json(path) for path in EXPECTED_ROOM_PAYLOADS
    }
    errors: list[str] = []
    for label, payload in room_packs.items():
        summary.loaded_files[f"room_pack:{payload.get('pack_id', label)}"] = label
        errors.extend(validate_room_pack(payload, label))
    return room_packs, errors


def _get_projection_object(external_id: str, category: str):
    """Find an imported projection object by its stable external id."""

    from evennia.objects.models import ObjectDB

    matches = ObjectDB.objects.get_by_tag(key=external_id, category=category)
    return matches.first() if matches else None


def _save_key(obj, key: str) -> None:
    if obj.key != key:
        obj.key = key
        obj.save(update_fields=["db_key"])


def _sync_aliases(obj, aliases: list[str]) -> None:
    current_aliases = sorted(obj.aliases.all())
    wanted_aliases = sorted(aliases)
    if current_aliases != wanted_aliases:
        obj.aliases.clear()
        if aliases:
            obj.aliases.batch_add(*aliases)


def _tag_projection(obj, external_id: str, category: str) -> None:
    if not obj.tags.get(external_id, category=category):
        obj.tags.add(external_id, category=category)


def _upsert_room(
    room_data: dict[str, Any],
    theme_id: str,
    realm_id: str,
    summary: StarterImportSummary,
):
    """Create or update one room projection."""

    from evennia import create_object

    room_id = room_data["room_id"]
    existing = _get_projection_object(room_id, ROOM_TAG_CATEGORY)
    created = existing is None
    room = existing or create_object("typeclasses.rooms.CrossoverRoom", key=room_data["title"])

    _save_key(room, room_data["title"])
    room.db.desc = room_data["desc"]
    room.db.details = room_data["details"]
    room.db.theme_id = theme_id
    room.db.realm_id = realm_id
    room.db.tone_tags = list(room_data["tone_tags"])
    room.db.room_id = room_id
    _tag_projection(room, room_id, ROOM_TAG_CATEGORY)

    if created:
        summary.created += 1
    else:
        summary.updated += 1
    return room


def _upsert_exit(
    exit_data: dict[str, Any],
    rooms_by_id: dict[str, Any],
    summary: StarterImportSummary,
):
    """Create or update one exit projection."""

    from evennia import create_object

    exit_id = exit_data["exit_id"]
    source_room = rooms_by_id[exit_data["from_room_id"]]
    destination_room = rooms_by_id[exit_data["to_room_id"]]
    existing = _get_projection_object(exit_id, EXIT_TAG_CATEGORY)
    created = existing is None
    exit_obj = existing or create_object(
        "typeclasses.exits.Exit",
        key=exit_data["key"],
        location=source_room,
        home=source_room,
        destination=destination_room,
    )

    _save_key(exit_obj, exit_data["key"])
    exit_obj.location = source_room
    exit_obj.home = source_room
    exit_obj.destination = destination_room
    exit_obj.db.exit_id = exit_id
    _sync_aliases(exit_obj, list(exit_data.get("aliases", [])))
    _tag_projection(exit_obj, exit_id, EXIT_TAG_CATEGORY)
    exit_obj.save()

    if created:
        summary.created += 1
    else:
        summary.updated += 1
    return exit_obj


def _upsert_anchor(
    anchor_data: dict[str, Any],
    pack_theme_id: str,
    pack_realm_id: str,
    realm_access: RealmAccessConfig,
    rooms_by_id: dict[str, Any],
    summary: StarterImportSummary,
):
    """Create or update one anchor projection."""

    from evennia import create_object

    anchor_id = anchor_data["anchor_id"]
    room = rooms_by_id[anchor_data["room_id"]]
    existing = _get_projection_object(anchor_id, ANCHOR_TAG_CATEGORY)
    created = existing is None
    anchor = existing or create_object(
        "typeclasses.objects.RealmAnchor",
        key=anchor_data["key"],
        location=room,
        home=room,
    )

    _save_key(anchor, anchor_data["key"])
    anchor.location = room
    anchor.home = room
    anchor.db.desc = anchor_data.get("desc", "")
    anchor.db.anchor_id = anchor_id
    anchor.db.anchor_kind = anchor_data["anchor_kind"]
    anchor.db.theme_id = pack_theme_id
    anchor.db.realm_id = pack_realm_id
    anchor.db.tone_tags = list(anchor_data.get("tone_tags", []))
    anchor.db.access_id = anchor_data.get("access_id", "")
    anchor.db.from_realm_id = realm_access.from_realm_id if anchor.db.access_id else ""
    anchor.db.to_realm_id = realm_access.to_realm_id if anchor.db.access_id else ""
    _sync_aliases(anchor, list(anchor_data.get("aliases", [])))
    _tag_projection(anchor, anchor_id, ANCHOR_TAG_CATEGORY)
    anchor.save()

    if created:
        summary.created += 1
    else:
        summary.updated += 1
    return anchor


def _apply_room_packs(
    room_packs: dict[str, dict[str, Any]],
    realm_access: RealmAccessConfig,
    summary: StarterImportSummary,
) -> None:
    """Project room packs into Evennia objects."""

    rooms_by_id: dict[str, Any] = {}

    for pack in room_packs.values():
        for room_data in pack.get("rooms", []):
            room = _upsert_room(room_data, pack["theme_id"], pack["realm_id"], summary)
            rooms_by_id[room_data["room_id"]] = room

    for pack in room_packs.values():
        for exit_data in pack.get("exits", []):
            _upsert_exit(exit_data, rooms_by_id, summary)

    for pack in room_packs.values():
        for anchor_data in pack.get("anchors", []):
            _upsert_anchor(
                anchor_data,
                pack_theme_id=pack["theme_id"],
                pack_realm_id=pack["realm_id"],
                realm_access=realm_access,
                rooms_by_id=rooms_by_id,
                summary=summary,
            )


def import_starter_world(dry_run: bool = True) -> StarterImportSummary:
    """
    Validate and summarize the Phase 01 starter world payloads.

    The current repo only contains metadata-level starter JSON, so this
    entrypoint performs validation and import planning. The write phase can
    be extended once room/exits payload files are added under `data/`.
    """

    summary = StarterImportSummary(dry_run=dry_run)

    payloads = {label: load_json(path) for label, path in SOURCE_FILES.items()}
    schemas = {label: load_json(path) for label, path in SCHEMA_FILES.items()}

    for label, path in SOURCE_FILES.items():
        summary.loaded_files[label] = str(path.relative_to(PROJECT_ROOT))

    for label, payload in payloads.items():
        validation_errors = validate_payload(payload, schemas[label], label)
        if validation_errors:
            summary.errors.extend(validation_errors)

    if summary.errors:
        return summary

    summary.base_world_id = payloads["base_world"]["world_id"]
    summary.theme_id = payloads["theme_module"]["theme_id"]
    summary.realm_access_id = payloads["realm_access"]["access_id"]

    realm_access = RealmAccessConfig.from_dict(payloads["realm_access"])
    summary.notes.append(
        f"Validated realm access {realm_access.access_id} "
        f"from {realm_access.from_realm_id} to {realm_access.to_realm_id}."
    )
    summary.notes.append(
        f"Theme {summary.theme_id} is allowed by base world {summary.base_world_id}."
    )

    missing_payloads = [
        path.relative_to(PROJECT_ROOT).as_posix()
        for path in EXPECTED_ROOM_PAYLOADS
        if not path.exists()
    ]
    if missing_payloads:
        summary.skipped += len(missing_payloads)
        summary.notes.append(
            "Write phase skipped because starter room payload files do not exist yet: "
            + ", ".join(missing_payloads)
        )
        summary.notes.append(
            "Next step: add room/exits payloads under data/base_world/ and "
            "data/themes/jinyong/ so importer can create projection objects."
        )
        return summary

    room_packs, room_pack_errors = load_room_packs(summary)
    summary.errors.extend(room_pack_errors)

    room_pack_link_errors = validate_room_pack_links(room_packs, realm_access)
    summary.errors.extend(room_pack_link_errors)

    if summary.errors:
        return summary

    for label, payload in room_packs.items():
        room_count = len(payload.get("rooms", []))
        exit_count = len(payload.get("exits", []))
        anchor_count = len(payload.get("anchors", []))
        summary.notes.append(
            f"{label}: {room_count} rooms, {exit_count} exits, {anchor_count} anchors ready for import."
        )

    if dry_run:
        summary.notes.append(
            "Dry-run only: use apply mode to create-or-update rooms, exits, and anchors."
        )
        return summary

    try:
        _apply_room_packs(room_packs, realm_access, summary)
    except Exception as err:  # pragma: no cover - surfaced in command output
        summary.errors.append(f"apply phase failed: {err}")
        return summary

    summary.notes.append(
        "Applied starter room packs to Evennia objects using stable-id upserts."
    )
    return summary


def format_summary(summary: StarterImportSummary) -> str:
    """Format a user-facing summary for shell or command output."""

    mode = "dry-run" if summary.dry_run else "apply"
    lines = [f"Starter importer summary ({mode})"]
    lines.append(f"Loaded files: {len(summary.loaded_files)}")
    for label, relative_path in summary.loaded_files.items():
        lines.append(f"- {label}: {relative_path}")

    if summary.base_world_id:
        lines.append(f"Base world: {summary.base_world_id}")
    if summary.theme_id:
        lines.append(f"Theme module: {summary.theme_id}")
    if summary.realm_access_id:
        lines.append(f"Realm access: {summary.realm_access_id}")

    lines.append(
        f"Counts: create={summary.created} update={summary.updated} "
        f"skip={summary.skipped} error={len(summary.errors)}"
    )

    if summary.notes:
        lines.append("Notes:")
        lines.extend(f"- {note}" for note in summary.notes)

    if summary.errors:
        lines.append("Errors:")
        lines.extend(f"- {error}" for error in summary.errors)

    return "\n".join(lines)
