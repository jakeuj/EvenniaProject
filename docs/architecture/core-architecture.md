# Core Architecture

## Purpose

This project is not a single-IP MUD. It is a crossover-capable Evennia MUD with:

- a Three Kingdoms base world
- launch content focused on a Jinyong-flavored jianghu layer
- later expansion through additional theme modules
- one character able to move across themes

## Core Principles

- Evennia is the runtime, not the source of game truth.
- `data/` is the long-term source of world and content truth.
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

## Recommended Root Structure

The layout below is a responsibility map, not a promise that every folder must exist on day one.

```text
EvenniaProject/
├─ server/          # Evennia runtime configuration and lifecycle
├─ commands/        # command entry points
├─ typeclasses/     # Evennia object classes and hooks
├─ world/           # Evennia-facing prototypes, batch files, help glue
├─ web/             # Evennia web integration
├─ data/            # source-of-truth world and content data
├─ systems/         # gameplay and rule truth
├─ services/        # use-case orchestration
├─ infrastructure/  # import/export/persistence integration
├─ tools/           # developer-operated helpers
├─ ai/              # AI-assisted generators and validators
└─ docs/
```

## Phase 01 Working Rule

Phase 01 should stay close to Evennia's native root-level layout.

Do this first:

- keep `server/`, `commands/`, `typeclasses/`, `world/`, and `web/` at repo root
- keep `docs/` and `data/` at repo root
- add project-owned packages only when a concrete use case appears

Likely first additions:

- `infrastructure/importers/`
- `systems/realms/`
- `tools/validators/` or `tools/scripts/`

Do not create broad empty trees just because the long-term architecture mentions them.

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

### `world/`

Responsible for:

- Evennia-facing prototypes
- batch commands
- starter help or bootstrap content
- lightweight bridge content that the runtime expects nearby

Not responsible for:

- being the only source of world truth
- replacing `data/base_world/` or `data/themes/`
- hiding importer-only logic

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

### `services/`

Responsible for:

- coordinating multi-step use cases
- connecting commands, systems, importer results, and presentation

Examples:

- starter onboarding flow
- realm entry orchestration
- quest progression calls spanning multiple systems

### `data/`

This is the long-term content truth.

Responsible for:

- `base_world`
- `theme_module`
- `realm_access`
- schemas
- structured starter content

Not responsible for:

- direct Evennia hooks
- runtime-only transient state

### `infrastructure/`

Responsible for:

- importers
- exporters
- persistence adapters
- external integration boundaries

This is where data gets projected into Evennia objects. Importers should not quietly become the source of truth.

### `tools/`

Responsible for developer-operated helpers such as:

- world graph checks
- validators
- scaffolding scripts
- debug helpers

Do not hide runtime rules here.

### `ai/`

Responsible for:

- generators
- validators
- content-drafting pipelines

AI output may assist authorship, but it must not become the only source of rule truth or world truth.

## Practical Rule

Use this shorthand when placing new code:

- Evennia runs the game
- `data/` owns content truth
- `systems/` own rule truth
- `infrastructure/` connects data and runtime
- `tools/` and `ai/` support developers and content production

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
