"""Starter-world importer entrypoint for Phase 01."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from systems.realms.records import RealmAccessConfig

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

    summary.notes.append(
        "Starter room payload files are present; extend this importer with create-or-update "
        "room, exit, and anchor projection logic next."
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
