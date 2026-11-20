# AGENTS.md

## Scope and entry points

- Harmonies is the current thesis direction. Treat formal topic approval as unverified until confirmed by the supervisor and the applicable STUDIS procedure. The eight-ball implementation and proposal are archived for possible standalone work in a few years. Reuse relevant utilities for Harmonies where useful.
- Keep the Harmonies feasibility slice to one personal board, base-game land biomes and opaque tokens on an ordinary tabletop. Compare single-frame and temporal reconstruction before adding a minimal registered Quest overlay. See [ARCHITECTURE.md](ARCHITECTURE.md) for the full scope, data flow, paths and evidence conventions.
- Unity 6.3 is fixed. Quest 3 standalone Android with OpenXR is the current deployment baseline. Target Python 3.14. Verify current versions and APIs when a change depends on them.
- OneDrive is for backup only. Work from the local checkout. External repositories have an opt-in refresh once per session. Ask before pulling or cloning them. The project origin is outside that routine. See [Repository workflow](docs/project-workflow.md#external-repositories).

## Change and test

- Check status and affected paths before editing, including local and ignored work and any Git visibility flags. Reuse existing code. Make the smallest readable change that preserves callers, formats, serialized Unity fields, GUIDs and Inspector bindings. Avoid unrelated refactors, dependencies and formatting.
- Edit the files directly when available. Copy code into chat only when requested or needed for manual application, and show the smallest runnable snippet or patch. For upstream code, verify license, record provenance and review the imported code.
- Run a baseline, then repeat the affected check after meaningful edits. Add a regression test for a defect or changed contract. Fix introduced failures or revert the AI-only change. For cross-runtime changes, test both ends against the same fixture.
- For uncertain changes or missing required checks, use `dev/ai/<task>` in a separate worktree when possible. Preserve local work. If isolation is blocked, leave the risky implementation out of the current branch. The user merges manually. Record test results and the rollback path. See [Review and rollback](docs/project-workflow.md#review-and-rollback).

## Context and model

- Find shared project conversations in [docs/shared-chats.txt](docs/shared-chats.txt). Consult relevant chats when needed and distinguish their reported context from verified project evidence.
- Start with targeted searches and relevant excerpts. Load architecture, skill bodies, handoffs and logs only as needed. Report paths, test results and blockers concisely. Avoid reprinting source, repeated summaries and full logs.
- Use a smaller available model and low reasoning for routine, reversible work. Escalate for difficult diagnosis, cross-runtime or protocol changes, and thesis methodology. Switch only at a useful checkpoint if the client supports it.
- Before compacting or switching models, preserve decisions, constraints, branch/base SHA, touched paths, verified tests, blockers and the next action. Keep exact evidence in source files or logs. Use chat compaction for conversation context and reopen exact excerpts when needed.
