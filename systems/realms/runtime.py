"""Runtime helpers for starter-slice projections and character state."""

from __future__ import annotations

from copy import deepcopy

ROOM_TAG_CATEGORY = "starter_room_id"
EXIT_TAG_CATEGORY = "starter_exit_id"
ANCHOR_TAG_CATEGORY = "starter_anchor_id"

DEFAULT_STARTER_ROOM_ID = "frontier_town"
STARTER_ROOM_ALIASES = {
    "base": DEFAULT_STARTER_ROOM_ID,
    "base_world": DEFAULT_STARTER_ROOM_ID,
    "frontier": DEFAULT_STARTER_ROOM_ID,
    "sanguo": DEFAULT_STARTER_ROOM_ID,
    "jinyong": "jianghu_forest_path",
    "jianghu": "jianghu_forest_path",
}

DEFAULT_CORE_PROFILE = {
    "level": 1,
    "resource_pool": {"hp": 100, "energy": 50},
    "equipment_slots": ["weapon", "body"],
    "global_reputation": {},
}

DEFAULT_THEME_OVERLAY = {
    "theme_reputation": {},
    "faction_affinities": {},
    "flags": [],
}


def get_projected_object(external_id: str, category: str):
    """Look up an imported Evennia object via its stable external id."""

    from evennia.objects.models import ObjectDB

    matches = ObjectDB.objects.get_by_tag(key=external_id, category=category)
    return matches.first() if matches else None


def get_starter_room(room_id: str):
    """Look up a starter room by its stable room id."""

    return get_projected_object(room_id, ROOM_TAG_CATEGORY)


def resolve_starter_room_id(selector: str | None) -> str:
    """Resolve a human-friendly selector to a stable starter room id."""

    normalized = (selector or "").strip().lower()
    if not normalized:
        return DEFAULT_STARTER_ROOM_ID
    return STARTER_ROOM_ALIASES.get(normalized, selector.strip())


def ensure_core_profile(character) -> dict:
    """Ensure the character has the minimum Phase 01 core profile."""

    profile = character.db.core_profile
    if not isinstance(profile, dict):
        profile = {}

    level = profile.get("level")
    if not isinstance(level, int):
        profile["level"] = DEFAULT_CORE_PROFILE["level"]

    resource_pool = profile.get("resource_pool")
    if not isinstance(resource_pool, dict):
        resource_pool = {}
    for key, value in DEFAULT_CORE_PROFILE["resource_pool"].items():
        if not isinstance(resource_pool.get(key), int):
            resource_pool[key] = value
    profile["resource_pool"] = resource_pool

    equipment_slots = profile.get("equipment_slots")
    if not isinstance(equipment_slots, list) or not equipment_slots:
        profile["equipment_slots"] = list(DEFAULT_CORE_PROFILE["equipment_slots"])

    global_reputation = profile.get("global_reputation")
    if not isinstance(global_reputation, dict):
        profile["global_reputation"] = {}

    theme_overlays = character.db.theme_overlays
    if not isinstance(theme_overlays, dict):
        character.db.theme_overlays = {}

    character.db.core_profile = profile
    return profile


def ensure_theme_overlay(character, theme_id: str) -> dict:
    """Ensure the character has the minimal overlay for a theme."""

    overlays = character.db.theme_overlays
    if not isinstance(overlays, dict):
        overlays = {}

    overlay = overlays.get(theme_id)
    if not isinstance(overlay, dict):
        overlay = deepcopy(DEFAULT_THEME_OVERLAY)

    if not isinstance(overlay.get("theme_reputation"), dict):
        overlay["theme_reputation"] = {}
    if not isinstance(overlay.get("faction_affinities"), dict):
        overlay["faction_affinities"] = {}
    if not isinstance(overlay.get("flags"), list):
        overlay["flags"] = []

    overlays[theme_id] = overlay
    character.db.theme_overlays = overlays
    return overlay


def place_character_in_starter_room(character, room_id: str | None = None):
    """Move a character to a starter room if that room has been imported."""

    resolved_room_id = resolve_starter_room_id(room_id)
    room = get_starter_room(resolved_room_id)
    if not room:
        return None

    changed = False
    if character.location != room:
        character.location = room
        changed = True
    if character.home != room:
        character.home = room
        changed = True
    if changed:
        character.save()
    character.db.prelogout_location = room
    return room
