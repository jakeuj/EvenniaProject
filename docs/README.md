# Docs Layout

Project markdown files should live under `docs/`, not the repo root.

Recommended layout:

- `docs/plans/`: roadmap, milestones, phase plans, execution checklists
- `docs/architecture/`: system boundaries, data flow, import pipeline, ADR-style decisions
- `docs/specs/`: feature specs, schemas, acceptance criteria, implementation-ready requirements
- `docs/content/`: world design, sect design, combat design, lore constraints
- `docs/setup/`: local setup, deployment notes, builder workflows

Current plan documents:

- `docs/plans/project-roadmap.md`
- `docs/plans/phase-01-playable-foundation.md`

Current architecture/content documents:

- `docs/architecture/system-blueprint.md`
- `docs/architecture/core-architecture.md`
- `docs/architecture/data-model.md`
- `docs/architecture/importer-architecture.md`
- `docs/architecture/crossover-world-model.md`
- `docs/content/crossover-tone-guidelines.md`

Current spec documents:

- `docs/specs/README.md`
- `docs/specs/theme-module-spec.md`
- `docs/specs/starter-importer-spec.md`
- `docs/specs/room-tone-spec.md`
- `docs/specs/realm-access-spec.md`
- `docs/specs/character-profile-spec.md`

Current setup/workflow documents:

- `docs/setup/gpt-authoring-guidelines.md`

Rule of thumb:

- If the file explains "what we want to build" or "in what order", put it in `docs/plans/`
- If the file explains "how the system is structured", put it in `docs/architecture/`
- If the file defines exact behavior, data shapes, or acceptance criteria for implementation, put it in `docs/specs/`
- If the file explains "what exists in the game world", put it in `docs/content/`

Current project direction:

- `base_world`: Three Kingdoms geopolitical foundation
- `theme_module`: content packs such as Jinyong, Xianjian, Touhou, anime, or Sengoku
- `realm_access`: world-native crossover entry points that let the same character travel between themes
