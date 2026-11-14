---
name: arpool-regression
description: Verify ARPool or Harmonies code changes, reproduce a Python or Unity regression, check a transport contract, or prepare a rollback and manual merge handoff.
---

1. From the repo root, read the applicable sections in `docs/project-workflow.md`. Identify affected entry points and check local flags before taking the baseline.
2. Select the smallest check that exercises the requested behaviour. For Python transport, use the device-free suite. For a protocol change, exercise Python and Unity with one fixture. For Unity integration, test the scene or prefab and report any remaining device check.
3. Rerun the baseline after the edit and isolate uncertain work as described in `AGENTS.md`. Record the tested branch or working tree, commands, results, unverified cases and rollback.
