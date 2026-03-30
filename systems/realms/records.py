"""Typed realm-access records used by importer and runtime code."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class RealmContinuity:
    """Continuity rules for crossing into another realm."""

    same_character: bool
    preserve_core_profile: bool
    preserve_inventory: bool
    overlay_strategy: str

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "RealmContinuity":
        return cls(
            same_character=payload["same_character"],
            preserve_core_profile=payload["preserve_core_profile"],
            preserve_inventory=payload["preserve_inventory"],
            overlay_strategy=payload["overlay_strategy"],
        )


@dataclass(slots=True)
class RealmAccessConfig:
    """Normalized realm-access record used by import and runtime layers."""

    access_id: str
    from_realm_id: str
    to_realm_id: str
    anchor_room_id: str
    trigger_mode: str
    gating_rules: list[str]
    return_policy: str
    continuity: RealmContinuity

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "RealmAccessConfig":
        return cls(
            access_id=payload["access_id"],
            from_realm_id=payload["from_realm_id"],
            to_realm_id=payload["to_realm_id"],
            anchor_room_id=payload["anchor_room_id"],
            trigger_mode=payload["trigger_mode"],
            gating_rules=list(payload["gating_rules"]),
            return_policy=payload["return_policy"],
            continuity=RealmContinuity.from_dict(payload["continuity"]),
        )
