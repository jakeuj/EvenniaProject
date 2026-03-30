# Importer Architecture

## Purpose

The importer layer turns structured project data into runnable Evennia objects and scripts.

It is the bridge between:

- `base_world`
- `theme_module`
- `realm_access`

and the runtime world the player actually explores.

## Importer Responsibilities

The importer should understand three content families:

- `base_world`
- `theme_module`
- `realm_access`

It should create or update:

- rooms
- exits
- NPCs
- tags
- scripts
- realm entry anchors

## Import Flow

```text
base_world / theme_module / realm_access
                ↓
             importer
                ↓
 room / exit / npc / tags / scripts
                ↓
 playable Evennia world
```

## Importer Boundaries

The importer is responsible for:

- reading structured files
- validating references
- creating or updating Evennia-side structures
- attaching metadata such as `theme_id`, `realm_id`, and `tone_tags`
- generating realm entry anchors from `realm_access`

The importer is not responsible for:

- inventing new world truth
- generating prose without a content source
- deciding combat formulas
- overriding manual runtime state as the new source of truth

## Runtime Truth Rules

- Static world structure should come from project data.
- Runtime state may live in Evennia db fields.
- Structural changes should go back to data files, not stay only in runtime edits.

## Starter Implementation Order

### 1. Base-world importer

First importer target:

- Three Kingdoms base-world slice
- frontier town
- road
- ancient battlefield

The first proof is room and exit creation with correct tags.

### 2. Theme-module importer

Second importer target:

- Jinyong starter realm
- inn
- forest
- cave
- sect outskirts

The second proof is that a theme realm can be loaded without flattening its tone into the base world.

### 3. Realm-access importer

Third importer target:

- a realm entry anchor
- trigger metadata
- continuity metadata

The third proof is that the same character can traverse from base world to theme realm.

## Validation Expectations

The importer path should validate:

- referenced files exist
- linked room IDs exist
- target theme and realm IDs are valid
- entry anchors point to real locations
- required tags can be attached

## Near-Term Goal

The importer layer should prove one full path:

1. import Three Kingdoms base-world rooms
2. import Jinyong starter realm rooms
3. import one crossover entry point
4. let the same character traverse that path cleanly
