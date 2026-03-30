# Core Architecture

## Purpose

This project is not a single-IP MUD. It is a crossover-capable Evennia MUD with:

- a Three Kingdoms base world
- launch content focused on a Jinyong-flavored jianghu layer
- later expansion through additional theme modules
- one character able to move across themes

## Core Principles

- Evennia is the runtime, not the source of game truth.
- The base world and theme modules must stay separated.
- Realm travel must be an in-world fiction mechanism, not a menu shortcut.
- Typeclasses hold object existence and hooks, not deep business rules.
- Commands translate input, not implement core game logic.
- Shared systems own combat, progression, reputation, quests, events, and realm travel.
- IP-specific names live in theme content, not in core rule vocabulary.

## Layered Architecture

```text
base_world data
theme_module data
realm_access data
        ↓
     importer
        ↓
Evennia objects / scripts / tags
        ↓
commands / services / systems
        ↓
same-character cross-theme play
```

## Evennia Game Dir Reality

For this project, the repo root is intended to become the Evennia game dir root.

That means `H:/repos/EvenniaProject` should eventually contain the standard Evennia game-dir folders directly:

```text
EvenniaProject/
├─ server/
├─ commands/
├─ typeclasses/
├─ world/
├─ web/
├─ docs/
├─ data/
└─ ...
```

This matters because `evennia --init mygame` creates a new child folder called `mygame/`; it does not turn the current non-empty repo root into a game dir in place.

## Suggested Project Layout

The layout below is a responsibility map, not the literal folder tree Evennia will generate on day one.

```text
EvenniaProject/
├─ server/
├─ commands/
├─ typeclasses/
├─ world/
│  ├─ base_world/
│  ├─ realm_access/
│  └─ realm_instances/
├─ data/
│  ├─ schemas/
│  ├─ base_world/
│  ├─ themes/
│  ├─ factions/
│  ├─ quests/
│  ├─ items/
│  └─ events/
├─ systems/
├─ services/
├─ infrastructure/
│  ├─ importers/
│  ├─ exporters/
│  ├─ persistence/
│  └─ cache/
├─ ai/
└─ docs/
```

## Module Boundaries

Phase 01 should stay close to Evennia's native root-level layout. Add `systems/`, `services/`, `infrastructure/`, or other project-specific packages only when a working slice proves they are needed.

## Module Boundaries

### `typeclasses/`

Responsible for:

- object classes
- Evennia hooks
- db / ndb / tag / lock attachment

Not responsible for:

- combat formulas
- quest engine rules
- realm transition rules
- theme switching logic

### `commands/`

Responsible for:

- receiving player input
- target parsing
- delegating to services

Not responsible for:

- direct combat math
- reputation calculation
- realm-access validation

### `systems/`

This is the rules core.

Recommended subsystems:

- `combat/`
- `progression/`
- `factions/`
- `reputation/`
- `realms/`
- `quests/`
- `events/`

### `systems/realms/`

This is the new crossover-critical subsystem.

Responsible for:

- travel gating
- same-character continuity
- theme overlay attachment
- return rules
- realm-triggered events

## Theme Tone Separation

Same-character cross-theme does not mean all spaces should feel mixed.

The architecture must support:

- base-world rooms with Three Kingdoms pressure and political texture
- Jinyong rooms with jianghu diction and sect tension
- future themes with their own room and NPC voice

Unless content is explicitly about crossover intrusion, do not mix multiple theme tones in one room.

## First Playable Slice

The first slice should prove:

1. A Three Kingdoms base-world zone works.
2. A Jinyong-flavored realm feels distinct.
3. The same character can enter that realm and keep core progress.

Starter locations:

- frontier town
- road
- ancient battlefield
- inn
- forest
- cave
- sect outskirts

Starter mechanics:

- movement
- room look
- dialogue
- basic combat
- rumors
- realm access proof point
