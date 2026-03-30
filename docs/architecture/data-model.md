# Data Model

## Purpose

This document defines the core data concepts that make the crossover architecture work.

These models should stay stable even if the visible IP mix changes later.

## `base_world`

`base_world` is the Three Kingdoms geopolitical foundation.

It is responsible for:

- geography
- cities
- roads
- frontier zones
- battlefield remnants
- court / warlord / local-power tensions
- default global reputation axes
- default shared energy vocabulary

It is not responsible for carrying every theme's lore payload.

## `theme_module`

`theme_module` is a pack of theme-specific content layered onto the game.

Every theme module should define at least:

- `theme_id`
- `realm_id`
- `entry_method`
- `faction_set`
- `energy_flavor`
- `content_packs`
- `tone_tags`

Examples:

- `jinyong`
- `xianjian`
- `touhou`
- `sengoku`

## `realm_access`

`realm_access` defines how a character enters and exits a themed realm.

It should express:

- anchor location
- trigger mode
- gating rules
- return policy
- continuity rules

Typical narrative devices:

- ancient relic
- rumor chain
- hidden passage
- rift
- sea route
- dream gate
- world event

## Character Model

The character model must be split into:

- `core profile`
- `theme overlays`

### `core profile`

This is the stable same-character identity.

It should hold:

- level
- base stats
- equipment slots
- global reputation
- shared progression

### `theme overlays`

Each theme adds an overlay to the same character.

It should hold:

- theme-specific faction relations
- theme resources
- realm reputation
- story flags

This split allows:

- same-character cross-theme play
- persistent identity
- theme-specific progression without polluting global state

## Vocabulary Abstraction

The core rule layer should use generic vocabulary:

- `resource_pool`
- `style_tree`
- `status_effect`
- `faction`
- `theme_id`
- `realm_id`
- `reputation_axis`

Visible labels should be mapped by theme:

- Jinyong: inner power, martial arts, deviation risk
- Xianjian: spirit power, immortal arts, spiritual imbalance
- Touhou: youkai power, card styles, boundary anomalies
- Sengoku: battle spirit, war doctrine, morale collapse

## Reputation Model

Reputation should be split at minimum into:

- `global_reputation`
- `theme_reputation`

Optional deeper axes may include:

- `court_reputation`
- `jianghu_reputation`
- `sect_reputation`
- `realm_reputation`

## Content Tagging Rules

Rooms, NPCs, quests, and events should all be taggable by:

- `theme_id`
- `realm_id`
- `tone_tags`

This is required to preserve tone separation across themes.

## Current Starter Files

Current starter examples in the repo:

- `data/base_world/sanguo_mainland.json`
- `data/themes/jinyong/theme-module.json`
- `data/realm_access/sanguo_to_jianghu_frontier.json`

Current schemas:

- `data/schemas/base-world.schema.json`
- `data/schemas/theme-module.schema.json`
- `data/schemas/realm-access.schema.json`
- `data/schemas/character-profile.schema.json`
