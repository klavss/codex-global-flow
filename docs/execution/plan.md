# Plan

## Objective

Verified:
- Make the repo GitHub-ready and locally installable like before by fixing the remaining install and compatibility bridge mismatch.

## Tier And Entry Check

- Task ID: `workflow-v2-install-bridge`
- Selected tier: `T2`
- Why this tier: the slice changed install ownership behavior, managed helper topology, upgrade migration, and uninstall safety
- Why a lower tier is not enough: the blast radius crosses global Codex config management, compatibility migration, and user-facing install behavior
- Owner: main Codex write lane
- Isolation expectation: keep one owner in the write lane; use single-thread fallback for this slice because delegated helper lanes were not explicitly requested
- Execution packet: top-level `docs/execution/*.md` packet for this single local slice

## Accepted Execution Brief

Verified:
- Inspect the current install, uninstall, manifest, packaged config, and GitHub install docs deeply.
- Replace the legacy helper-name bridge with the canonical Workflow V2 helper topology for the full install path.
- Add safe upgrade behavior so existing installs do not keep stale managed files or config tables.
- Keep the repo-first Workflow V2 model and BotBrigade identity already in place.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The accepted brief, success criteria, and proof path do not conflict.
- The implementation scope stays on install and compatibility behavior, not another broad workflow redesign.

## Success Criteria

| Acceptance criterion | Planned evidence | Evidence owner | Status |
| --- | --- | --- | --- |
| A fresh full install wires the canonical Workflow V2 helper names instead of the legacy bridge-only names. | Updated `package/install-spec.json`, packaged workflow fragment, and package tests. | `Builder` | `passed` |
| Reinstalling over an older install safely removes stale managed helper files and config tables. | Manifest-aware package-manager logic plus migration tests. | `Builder` | `passed` |
| Uninstall still restores or preserves user-owned state correctly after the migration. | Package-manager tests covering backup and restore behavior. | `Validator` | `passed` |
| The README truthfully documents clone-and-install and upgrade behavior for GitHub users. | Updated install docs and compatibility notes. | `Documenter` | `passed` |
| The full repo suite still passes after the install-bridge changes. | `python3 -m unittest discover -s tests -p 'test_*.py'`. | `Validator` | `passed` |

## Constraints And Assumptions

Verified:
- Keep diffs scoped to install and compatibility behavior plus the docs and tests needed to prove it.
- Preserve one owner in the write lane.
- Keep the repo-first `.codex/` model canonical even if the full install path becomes more coherent.
- Prefer a reversible migration over a hard break.

Inferred:
- The smallest useful finish is safe migration from legacy helper names to canonical names, not another package format rewrite.

## Non-Goals

- No new workflow-core redesign.
- No new remote installer or packaging backend.
- No live automation scheduling work.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| migrations or data-model changes | the install manifest and managed helper topology needed safe upgrade behavior | local package-manager code and existing manifest contract | main thread | `done` |
| UX, DX, or operator-surface choice | GitHub clone-and-install behavior and helper discoverability changed user setup | local docs and install scripts | main thread | `done` |
| testing-strategy uncertainty | the migration path needed strong reinstall and uninstall proof | local package tests | main thread | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice changed install behavior, compatibility migration, and the packaged helper topology
- Path: `docs/adr/ADR-0008-install-bridge-helper-topology-and-manifest-migration.md`

## Rollback, Reversibility, And Observability

Verified:
- Rollback path is package-level: revert the install-spec, package-manager migration logic, package tests, and related docs together if the new install bridge proves unsafe.
- Stop condition: hold merge or completion if reinstall, uninstall, or backup-restore behavior becomes ambiguous.
- Required signals: passing package-manager tests, passing workflow scripts, and passing the full repo suite.

## Affected Surfaces

- `docs/execution/working-memory.md`
- `docs/execution/plan.md`
- `package/install-spec.json`
- `package/codex-home/config.workflow.toml`
- `scripts/package_manager.py`
- `README.md`
- `skills/README.md`
- `docs/codex-app-workflow.md`
- `.agents/skills/botbrigade/references/codex-stack.md`
- `docs/workflow-v2-design.md`
- `docs/execution/backlog.md`
- `docs/adr/ADR-0003-repo-scoped-codex-config-and-agent-topology.md`
- `docs/adr/ADR-0007-final-workflow-v2-stabilization-and-bridge-deferral.md`
- `docs/adr/ADR-0008-install-bridge-helper-topology-and-manifest-migration.md`
- `tests/test_package_manager.py`
- `tests/test_workflow_integrity.py`
- closeout artifacts under `docs/execution/`

## Milestones And Review Loops

1. [x] Inspect the current install, uninstall, manifest, and README surfaces.
2. [x] Implement manifest-aware migration from legacy helper names to canonical Workflow V2 names.
3. [x] Refresh full-install docs so GitHub clone-and-install stays honest.
4. [x] Rerun package tests, workflow scripts, and the full suite.
5. [x] Refresh ADR and closeout artifacts with residual risks.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: none for this slice because the task proceeded under recorded single-thread fallback
- Useful slash commands: `/status`, `/diff`, `/review`
- Suggested branch: `codex/workflow-v2-install-bridge`
- Suggested worktree: `../worktrees/workflow-v2-install-bridge`
- Handoff or resume note: start with the install spec, package manager, and package tests

## Validation Strategy

- Run the workflow scripts:
  - `./scripts/workflow/preflight.sh`
  - `./scripts/workflow/audit-workflow.sh`
  - `./scripts/workflow/commit-check.sh`
  - `./scripts/workflow/ship-check.sh`
- Run targeted suites:
  - `python3 -m unittest tests.test_package_manager -v`
  - `python3 -m unittest tests.test_workflow_integrity -v`
  - `python3 -m unittest tests.test_workflow_enforcement -v`
- Run the full suite:
  - `python3 -m unittest discover -s tests -p 'test_*.py'`

## Docs, Rollout, And Deferred Impact

- This slice resolves the main shipped install mismatch.
- The final closeout should clearly separate what is now install-safe from any remaining optional polish, such as live automation dogfooding and package-surface cleanup.
- Package-surface cleanup beyond the shipped bridge, such as duplicate `AGENTS.md` ownership, stays deferred.

## Resume Guide

- Start with `docs/execution/working-memory.md` for the current scope and waiver.
- Then inspect `package/install-spec.json`, `scripts/package_manager.py`, and `tests/test_package_manager.py`.
- Finish by rerunning package tests, workflow scripts, and the full suite if anything changes.
