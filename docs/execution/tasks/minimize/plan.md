# Plan

This is the accepted execution contract for the Workflow V1 reset.

## Objective

Verified:
- Turn the repo into the lightest truthful version of itself without losing the parts that materially improve planning quality, implementation quality, maintainability, modularity, review pressure, and handoff safety.

## Tier And Entry Check

- Task ID: `minimize`
- Selected tier: `T2`
- Why this tier: the reset changes workflow contracts, repo bootstrap behavior, control surfaces, docs, tests, and agent topology.
- Why a lower tier is not enough: a loose cleanup could silently damage the one-path workflow, task continuity, or proof gates.
- Owner: Codex main thread
- Isolation expectation: one write lane with recorded `single-thread fallback`
- Execution packet: `docs/execution/tasks/minimize/`

## Accepted Execution Brief

Verified:
- Ship a repo-first Workflow V1 that has one clear front door, one task-packet memory model, one obvious non-trivial task-start command, one concise repo policy file, one operator guide, one packet guide, only the highest-value helper roles, only repo bootstrap, and no user-global install bridge or duplicate workflow docs.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The kept surfaces, deleted surfaces, and proof plan tell the same story.
- The repo no longer depends on fallback packet files, bridge docs, hook-first behavior, or compatibility shims.
- The surviving workflow still preserves planning, challenge pressure, review pressure, QA, tests, research triggers, and safe handoff.

## Success Criteria

| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
| --- | --- | --- | --- | --- |
| The repo has one clear human-facing front door. | Rewritten `README.md`, `AGENTS.md`, `docs/workflow.md`, and `docs/task-packets.md`. | A newcomer still has to choose between multiple workflow docs, bridges, or fallback packet paths. | owner | `passed` |
| The only non-trivial execution-memory model is `docs/execution/tasks/<task-id>/`. | Deleted top-level packet files and old task packets, updated scripts, updated docs, stale-reference audit. | Scripts or docs still point at `docs/execution/*.md`, root shims, or compatibility packet paths. | owner | `passed` |
| Repo bootstrap is honest and minimal. | `scripts/workflow/repo_kit.py` `init` and `doctor`, temp-repo smoke test, contract tests. | Bootstrap still copies bridge baggage, live task packets, or legacy helper surfaces. | owner | `passed` |
| The surviving `.codex` and skill surfaces match the lighter workflow. | Pruned `.codex/config.toml`, reduced agent set, condensed BotBrigade skills, contract tests. | Deleted roles or deleted docs are still referenced, or the skill still routes through stale surfaces. | owner | `passed` |
| Deterministic quality gates stay strong but smaller. | Updated `preflight.sh`, `ship-check.sh`, `workflow_guard.py`, repo tests, and packet evidence. | The cleanup removes review/test discipline or keeps extra gates that no longer pay rent. | owner | `passed` |

## Constraints And Assumptions

Verified:
- Keep one write lane.
- Keep tracked execution memory strong enough that long threads do not drift away from the plan.
- Keep planning, clean-slate critique, code review, QA review, tests, and research triggers.
- Prefer deletion over invention.
- This is a personal workflow repo, not a consumer product, so graceful legacy support is not required.

Inferred:
- Repo bootstrap into other repos should still install the full repo workflow kit, not just the minimal docs in this repo.
- The hook path can be removed entirely without losing needed enforcement because explicit scripts remain.

## Non-Goals

- Preserve full global install or BotBrigade-only install compatibility.
- Preserve duplicate workflow docs, migration history, or duplicate packet surfaces for archival convenience.
- Keep every existing helper role or every helper-facing reference file.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| major architecture decision | the reset changes the repo's workflow contract and surface ownership | official OpenAI Codex docs plus the repo surface audit | owner | `done` |
| testing-strategy uncertainty | the cleanup replaces large suites with a smaller contract suite | local repo tests and guard behavior | owner | `pending` |
| UX, DX, or operator-surface choice | the front door and operator docs are being collapsed hard | local repo docs plus official Codex docs for trusted-clone surfaces | owner | `done` |
| Codex capability or tooling behavior | the reset removes hook-first behavior and keeps repo `.codex/config.toml` | official OpenAI docs checked on `2026-04-05` | owner | `done` |

Research update rule:
- Current-doc checks already confirmed that repo `.codex/config.toml` is a valid trusted-clone surface, `AGENTS.md` should stay small, skills are the right reusable workflow surface, and hooks remain under development.
- Because those checks confirmed the accepted plan instead of changing it, no extra `research-note.md` is needed right now.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: removal of the bridge, collapse of the doc set, pruning of helper roles, and replacement of bootstrap and guard contracts
- Stable boundaries or invariants: keep repo `.codex/config.toml` as the trusted-clone app surface; keep `.agents/skills/*` as the reusable workflow entry points; keep task packets under `docs/execution/tasks/<task-id>/`; keep one write lane; keep explicit proof and review gates
- Rejected options worth recording: keep a minimal global bridge; keep top-level fallback packets; keep hook-first behavior; keep extra helper roles and reference sprawl
- Compatibility, migration, or control-surface constraints: do not leave stale references to deleted bridge or fallback surfaces anywhere in the repo

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this is a workflow-contract and control-surface reset
- Path: `docs/adr/ADR-0001-workflow-v1-reset.md`
- Status: `accepted`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the cleanup commit or branch if the simplified workflow loses critical planning, proof, or bootstrap behavior
- Reversibility limits: bridge surfaces and old docs will be deleted, so rollback depends on Git history rather than preserved shims
- Stop condition: stop if the repo can no longer bootstrap another repo cleanly, can no longer maintain one clear task-packet path, or loses meaningful review or test discipline
- Observability signals to watch: `validate-worktree`, `preflight`, `ship-check`, repo tests, temp-repo bootstrap smoke test, and stale-reference grep results
- Expected failure modes: stale doc references, guards that still expect deleted files, bootstrap copying the wrong surfaces, skill or config references to removed roles, or tests still asserting old bridge behavior

## Affected Surfaces

- `README.md`
- `AGENTS.md`
- `.codex/config.toml`
- `.codex/agents/*.toml`
- `.agents/skills/botbrigade*`
- `docs/workflow.md`
- `docs/task-packets.md`
- `docs/execution/templates/*`
- `docs/adr/*`
- `scripts/workflow/*`
- `scripts/workflow/repo_kit.py`
- `tests/*`
- delete-only surfaces under `package/`, `skills/`, root shims, duplicate docs, old ADRs, old packets, hook files, and transitional workflow files

## Milestones And Review Loops

1. [x] Lock the packet, ADR path, and target state.
2. [x] Remove duplicate memory and bridge surfaces, then rebuild the front door.
3. [x] Simplify `.codex`, skills, bootstrap, and guards to the new contract.
4. [x] Replace tests, run proof, refresh evidence, and finish the audit.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, tests, review notes, and drift rationale still match the simplified target state.

## Codex App Routing

- Owner lane: Codex main thread
- Recommended repo `.codex` helpers: `planner`, `clean_slate_reviewer`, `architecture_reviewer`, `code_reviewer`, `qa_reviewer`, `docs_researcher`, `context_keeper`
- Useful slash commands: none required for this run
- Suggested branch: `codex/minimize`
- Suggested worktree: `../worktrees/minimize`
- Handoff or resume note: treat `docs/execution/tasks/minimize/` plus `docs/adr/ADR-0001-workflow-v1-reset.md` as the authoritative resume pair

## Validation Strategy

- Before broad edits: keep the packet current and keep the same-thread challenge and architecture sanity notes visible in the packet.
- During cleanup: rerun the smallest relevant checks after each phase and classify drift.
- Final proof must include:
  - `./scripts/workflow/validate-worktree.sh --task-id minimize`
  - `./scripts/workflow/preflight.sh --task-id minimize`
  - `./scripts/workflow/ship-check.sh --task-id minimize`
  - repo tests
  - a temp-repo bootstrap smoke test using `python3 scripts/workflow/repo_kit.py init`
  - a stale-reference grep that proves deleted bridge, hook, and fallback packet surfaces are gone

## Docs, Rollout, And Deferred Impact

- `README.md`, `AGENTS.md`, `docs/workflow.md`, and `docs/task-packets.md` were collapsed to the new front door.
- Templates under `docs/execution/templates/` were refreshed.
- The ADR set was reduced to `ADR-template.md` plus one core reset ADR.
- `release-rollout-note.md` now captures the migration and rollback story for the reset.
- No deferred cleanup is recorded in `backlog.md`.

## Resume Guide

- The implementation and proof work are complete.
- The remaining work is only the user-facing closeout summary and merge recommendation.
