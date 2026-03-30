# Crossover World Model

## Purpose

This project uses a layered world model instead of a flat mixed-IP map.

The target experience is:

- one game
- one account
- one character
- multiple themes
- each theme keeps its own atmosphere

## Layers

### 1. `base_world`

`base_world` is the Three Kingdoms foundation.

It defines:

- geography
- cities
- roads
- war pressure
- court and warlord tensions
- default global reputation axes

It does not contain every theme's full content payload.

### 2. `theme_module`

A `theme_module` is a content pack with its own:

- `theme_id`
- `realm_id`
- `faction_set`
- `energy_flavor`
- `content_packs`
- `tone_tags`

This lets the project keep:

- Jinyong as jianghu
- Xianjian as xianxia / spiritual fantasy
- Touhou as boundary-driven youkai fantasy
- Sengoku as castle-town / daimyo conflict

without flattening them into one tone.

### 3. `realm_access`

`realm_access` connects the base world and theme realms through in-world devices.

Examples:

- ancient battlefield relic
- inn rumor chain
- mountain pass
- sea expedition
- rift event
- dream gate

The transition must feel like world fiction, not a menu teleport.

### 4. `character core`

The character keeps one stable core profile:

- level
- base combat stats
- equipment slots
- global reputation

### 5. `theme overlays`

Each theme attaches an overlay to the same character:

- theme-specific faction relations
- theme resources
- realm reputation
- story flags

This is how the same character can travel across themes without rebuilding identity.

## Data Files

The current starter files are:

- `data/base_world/sanguo_mainland.json`
- `data/themes/jinyong/theme-module.json`
- `data/realm_access/sanguo_to_jianghu_frontier.json`

Schema files are:

- `data/schemas/base-world.schema.json`
- `data/schemas/theme-module.schema.json`
- `data/schemas/realm-access.schema.json`
- `data/schemas/character-profile.schema.json`

## Writing Rules

- Every room, event, NPC, and quest should be taggable by `theme_id`, `realm_id`, and `tone_tags`.
- Theme-specific diction should stay inside the relevant realm unless a crossover event explicitly mixes tones.
- IP names belong in theme data, not in the core system vocabulary.

## First Slice

The first slice should prove:

1. A Three Kingdoms base world zone works.
2. A Jinyong-flavored theme zone feels distinct.
3. The same character can enter the Jinyong zone from the base world and keep core progress.
