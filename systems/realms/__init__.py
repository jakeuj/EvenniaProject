"""Realm-system primitives for crossover travel and overlays."""

from .records import RealmAccessConfig, RealmContinuity
from .runtime import (
    ANCHOR_TAG_CATEGORY,
    DEFAULT_STARTER_ROOM_ID,
    EXIT_TAG_CATEGORY,
    ROOM_TAG_CATEGORY,
    ensure_core_profile,
    ensure_theme_overlay,
    get_projected_object,
    get_starter_room,
    place_character_in_starter_room,
    resolve_starter_room_id,
)

__all__ = [
    "ANCHOR_TAG_CATEGORY",
    "DEFAULT_STARTER_ROOM_ID",
    "EXIT_TAG_CATEGORY",
    "ROOM_TAG_CATEGORY",
    "RealmAccessConfig",
    "RealmContinuity",
    "ensure_core_profile",
    "ensure_theme_overlay",
    "get_projected_object",
    "get_starter_room",
    "place_character_in_starter_room",
    "resolve_starter_room_id",
]
