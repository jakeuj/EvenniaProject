# GPT Authoring Guidelines

## Purpose

Use this guide when asking GPT or other planning agents to produce design docs, implementation plans, specs, or migration proposals for this repository.

The goal is to keep AI output aligned with the current project architecture instead of drifting into greenfield rewrites.

## Read These First

Treat these files as the current source of planning and architectural truth:

- `docs/plans/phase-01-playable-foundation.md`
- `docs/architecture/core-architecture.md`
- `docs/architecture/data-model.md`
- `docs/architecture/importer-architecture.md`
- `docs/specs/starter-importer-spec.md`
- `docs/specs/realm-access-spec.md`
- `docs/specs/character-profile-spec.md`

If a new AI proposal conflicts with these files, the proposal should explain the conflict explicitly instead of silently replacing the current direction.

## Current Project Facts

- `H:/repos/EvenniaProject` is already the Evennia game-dir root.
- `Evennia` is the runtime framework, not the source of world truth.
- `data/` is the long-term source of structured content truth.
- `docs/specs/` contains implementation-ready contracts.
- `infrastructure/` holds importer and integration code.
- `systems/` holds gameplay and rules logic.
- The project direction is:
  - Three Kingdoms `base_world`
  - Jinyong first playable `theme_module`
  - same-character cross-theme travel through `realm_access`

## Hard Constraints

When generating new docs or plans, do not violate these rules unless the proposal is explicitly a migration plan.

### 1. Do Not Reset the Repo Structure

Do not invent a parallel top-level layout such as:

- `world/design/`
- `world/compiled/`
- `world/evennia_bridge/`

unless the proposal first explains why the current split is insufficient and how migration would work from:

- `docs/`
- `data/`
- `infrastructure/`
- `systems/`

### 2. Respect the Active Phase

Current execution is still Phase 01 playable foundation.

This means AI output should prefer:

- small playable slices
- importer-friendly starter data
- incremental changes
- minimal new abstractions

and should avoid proposing a full production pipeline as if the project were still greenfield.

### 3. Reuse Existing Vocabulary

Prefer the current repository terms:

- `base_world`
- `theme_module`
- `realm_access`
- `core_profile`
- `theme_overlays`
- `theme_id`
- `realm_id`
- `tone_tags`
- `starter_room_pack`

Do not casually rename these into a parallel terminology set.

### 4. Do Not Flatten the Base World into a Theme

The Three Kingdoms foundation is currently the base-world layer, not just another interchangeable theme module.

Avoid proposals that turn the main world into:

- `theme_id=sanguo`
- one more peer module beside `jinyong`

unless the proposal explicitly argues for a data-model change.

### 5. Treat XYZGrid as Optional

`XYZGrid` is a topology tool, not the default backbone of the whole project.

AI may suggest `XYZGrid` when there is a concrete topology need such as:

- large outdoor traversal
- coordinate-heavy regions
- pathfinding-heavy layouts
- ASCII-defined subworlds

But AI should not assume:

- all areas must become grid maps
- current Phase 01 should migrate to grid-first worldbuilding
- `map.md -> mapmd-json -> xyzgrid compiler` is automatically the next step

If `XYZGrid` is proposed, label it as one of:

- `future-phase option`
- `experimental pilot`
- `migration candidate`

unless the user explicitly asks for immediate adoption.

## Directory Mapping Rules

When AI suggests files, they should map to the current repo layout:

- planning docs -> `docs/plans/`
- architecture docs -> `docs/architecture/`
- implementation specs -> `docs/specs/`
- content/worldwriting docs -> `docs/content/`
- workflow/setup notes -> `docs/setup/`
- source-of-truth data -> `data/`
- importer/integration code -> `infrastructure/`
- rule logic -> `systems/`
- Evennia runtime hooks -> `commands/`, `typeclasses/`, `server/`, `world/`

## Preferred Proposal Style

Ask AI to produce incremental proposals rather than replacement architectures.

Every substantial proposal should include:

1. What already matches the current repo
2. What conflicts with the current repo
3. What should remain unchanged
4. What belongs in Phase 01, Phase 02, or later
5. If new mechanisms are introduced, how they connect to existing files and data

## Required Output Template

For non-trivial proposals, ask AI to structure the answer like this:

```md
## Fit With Current Repo

## Conflicts or Drift

## Keep As-Is

## Incremental Adoption Plan

## Phase Placement

## File/Folder Impact
```

This makes it easier to compare the proposal against the current repository instead of accidentally treating the output as a clean-slate blueprint.

## Warning Signs

Be cautious when AI does any of the following:

- proposes a new canonical folder tree without mapping it to the current one
- treats `XYZGrid` as mandatory without proving a topology need
- skips over the current `starter importer` path
- replaces current JSON starter data with a new authoring format immediately
- proposes many empty framework folders instead of one playable slice
- mixes `base_world` and `theme_module` semantics

## Copy-Paste Prompt

Use or adapt the block below when asking GPT for future planning work:

```md
Please treat the following as fixed project context:

1. `H:/repos/EvenniaProject` is already the Evennia game-dir root.
2. `data/` is the source of structured content truth.
3. `docs/specs/` contains implementation-ready specs.
4. `infrastructure/` is for importers/integration.
5. `systems/` is for gameplay/rule logic.
6. The current active phase is `docs/plans/phase-01-playable-foundation.md`.
7. Existing repo vocabulary must be reused: `base_world`, `theme_module`, `realm_access`, `core_profile`, `theme_overlays`, `theme_id`, `realm_id`, `tone_tags`.
8. `XYZGrid` is optional, not the default world backbone.
9. Do not invent a parallel top-level folder structure unless you provide an explicit migration plan.

Before proposing anything substantial, read and align with:

- `docs/architecture/core-architecture.md`
- `docs/architecture/data-model.md`
- `docs/architecture/importer-architecture.md`
- `docs/specs/starter-importer-spec.md`
- `docs/specs/realm-access-spec.md`
- `docs/specs/character-profile-spec.md`

In your answer, include:

- Fit with current repo
- Conflicts or drift
- Keep as-is
- Incremental adoption plan
- Phase placement
- File/folder impact

If you mention `XYZGrid`, `map.md`, or a new compiler pipeline, explicitly mark whether it is:
- Phase 01 work
- later-phase option
- experimental pilot
- migration candidate
```
