# Docs Layout

Project markdown files should live under `docs/`, not the repo root.

Recommended layout:

- `docs/plans/`: roadmap, GPT-generated plans, implementation blueprints, milestone checklists
- `docs/architecture/`: system boundaries, data flow, import pipeline, ADR-style decisions
- `docs/content/`: world design, sect design, combat design, lore constraints
- `docs/setup/`: local setup, deployment notes, builder workflows

Current plan documents:

- `docs/plans/project-roadmap.md`
- `docs/plans/system-blueprint.md`

Rule of thumb:

- If the file explains "what we want to build" or "in what order", put it in `docs/plans/`
- If the file explains "how the system is structured", put it in `docs/architecture/`
- If the file explains "what exists in the game world", put it in `docs/content/`
