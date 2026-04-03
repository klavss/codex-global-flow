# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Implement Phase 4 of Workflow V2 by making worktree usage, handoff, setup scripts, branch discipline, and Codex app guidance operationally strong and easy to follow inside the Codex app.

## Tier And Entry Check

- Task ID: `workflow-v2-phase-4`
- Selected tier: `T2`
- Why this tier: the slice changes workflow rules, setup scripts, task-packet bootstrap behavior, branch and worktree guidance, maintainer docs, and Codex app operating guidance.
- Why a lower tier is not enough: the blast radius crosses workflow contracts, handoff safety, background automation behavior, and the repo's recommended operating model.
- Owner: main Codex write lane
- Isolation expectation: keep one owner in the write lane; record `single-thread fallback` because this run cannot spawn read-only helpers unless the user explicitly asks for delegation.
- Execution packet: `docs/execution/tasks/workflow-v2-phase-4/`

## Accepted Execution Brief

Verified:
- Audit the existing Phase 4 docs, scripts, tests, and ADR surfaces as one operating system.
- Tighten the worktree protocol so it explains when worktrees are required, how detached-head worktrees become branch-backed tasks, how handoff interacts with ignored files, and how canonical packet memory survives across Local, Worktree, and Automation-on-Worktree.
- Refine bootstrap scripts so a fresh worktree can prepare the shared task-packet root and optionally bootstrap and validate a named task packet in one command without inventing hidden local state.
- Update the Codex app docs and README so maintainers have a practical, current workflow for local environments, setup scripts, top-bar actions, handoff, and mixed local plus background automation.
- Keep local-environment guidance honest: use the documented Codex settings flow and repo scripts, but do not invent a checked-in local-environment config filename when the official docs do not publish one.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The accepted brief, success criteria, and proof path do not conflict.
- Risks, non-goals, and affected surfaces are explicit enough to build responsibly.
- Triggered architecture review, ADR state, and `T2` rollback or observability notes are explicit before broad implementation starts.

## Success Criteria

Rule:
- Each row should describe a concrete user-visible or maintainer-visible outcome, name the exact evidence that should prove it, and name at least one meaningful failure, bypass, or regression case the proof should catch.

| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
| --- | --- | --- | --- | --- |
| The worktree protocol tells users when to stay local, when to open a worktree, when to use automation-on-worktree, and what must be true before broad implementation starts. | Updated `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, `README.md`, and targeted integrity assertions. | Users still cannot tell how detached-head worktrees, branch naming, handoff, or automation isolation fit together. | owner | `passed` |
| Bootstrap scripts support predictable new-worktree setup and a low-friction task-packet bootstrap path. | Updated `scripts/workflow/setup-worktree.sh`, `scripts/workflow/validate-worktree.sh`, `docs/execution/tasks/README.md`, and script coverage in `tests/test_workflow_integrity.py`. | A fresh worktree still needs hidden manual steps, or the task packet is easy to create incorrectly. | owner | `passed` |
| Canonical packet memory stays handoff-safe across Local, Worktree, and background automation. | Updated worktree docs, Codex workflow docs, ADR-0004, and integrity tests that check ignored-scratch guidance and packet routing. | Handoff guidance still implies that ignored scratch or unstated local state will survive across checkouts. | owner | `passed` |
| The repo gives a practical Codex app workflow with clear local-environment and quick-action guidance without inventing an undocumented config file. | Updated `README.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, and official-doc research note for local environments, worktrees, and automations. | The repo claims a stable checked-in local-environment config surface that current docs do not actually define. | owner | `passed` |
| Tests prove the new operational path stays aligned as the docs and scripts evolve. | `python3 -m unittest tests.test_workflow_integrity -v` plus bootstrap and workflow check commands recorded in the task packet. | Future edits silently break the combined bootstrap flow, worktree naming guidance, or app-action documentation. | owner | `passed` |

## Constraints And Assumptions

Verified:
- Keep one owner in the write lane.
- Do not overwrite or revert unrelated in-progress repo changes.
- Keep `.botbrigade/` scratch-only and non-canonical.
- Use tracked docs and scripts as the source of truth instead of inventing hidden Codex app state.

Inferred:
- Most Phase 4 artifacts already exist in draft form, so this slice is a hardening pass rather than a greenfield build.
- The official docs support local environments, worktree setup scripts, handoff, and app actions, but the local-environment page still does not publish a stable generated filename for the checked-in config file. This means the safest repo-owned surface is still the script commands plus settings guidance.
- The current branch remains `codex/workflow-v2-review` because the worktree already contains unrelated in-progress changes. The protocol should still recommend `codex/workflow-v2-phase-4` as the ideal branch name for a clean run.

## Non-Goals

- No attempt to invent or reverse-engineer a checked-in local-environment config file format.
- No new automation schedule definitions in this slice.
- No changes to the installer bridge beyond doc touchpoints needed to keep the workflow story honest.
- No new enforcement rules in `workflow_guard.py` unless the script changes require them directly.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not the main risk in this slice | n/a | owner | `not-needed` |
| major architecture decision | the slice changes the repo's operational worktree contract and branch or packet discipline | `docs/workflow-v2-design.md`, `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md`, and local workflow docs | owner | `done` |
| performance-sensitive work | not a main concern here | n/a | owner | `not-needed` |
| security-sensitive work | background automations, local mode, and full-access worktrees carry operator risk | official Codex automations and worktree docs plus local workflow docs | owner | `done` |
| migration or data-model change | the slice changes bootstrap and handoff guidance that people will follow across old and new task packets | local workflow docs, ADR-0004, and bootstrap scripts | owner | `done` |
| testing-strategy uncertainty | the slice needs the smallest useful script and docs coverage for the combined bootstrap path | `tests/test_workflow_integrity.py` and existing script behaviors | owner | `done` |
| UX, DX, or operator-surface choice | the main outcome is a practical Codex app operating guide for humans and automations | `README.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, and `docs/worktree-protocol.md` | owner | `done` |
| Codex capability or tooling behavior | the slice depends on current local-environment, worktree, handoff, app-action, and automation behavior | official OpenAI Codex app docs for local environments, worktrees, automations, and config | owner | `done` |
| unknown or evolving domain | Codex app behavior and docs may continue to move | official OpenAI Codex docs | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: worktree setup behavior, branch naming, task-packet bootstrap, handoff rules, mixed automation guidance, and Codex app operating instructions
- Stable boundaries or invariants: keep one owner in the write lane; keep tracked task packets as canonical shared memory; keep `.botbrigade/` scratch-only; keep repo-owned scripts as the canonical bootstrap surface; keep bridge and repo-first surfaces clearly separated
- Rejected options worth recording: inventing a guessed local-environment config file; making ignored scratch handoff-safe by convention; hiding branch-discipline rules inside unstated app behavior
- Compatibility, migration, or control-surface constraints: fresh Codex worktrees start detached HEAD by default, so the repo must explain how branch naming is restored before long-lived work; handoff uses Git operations, so ignored files do not move with the thread

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice refines the durable worktree, handoff, and task-packet operating contract for Workflow V2
- Path: `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md`
- Status: `update-if-needed`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the Phase 4 doc, script, ADR, and test updates together
- Reversibility limits: the worktree protocol, bootstrap scripts, and tests need to roll back together, otherwise the repo will describe one operating flow while validating another
- Stop condition: hold completion if the docs, scripts, and integrity tests disagree about branch discipline, task-packet bootstrap, or handoff-safe memory
- Observability signals to watch: `validate-worktree`, `preflight`, `python3 -m unittest tests.test_workflow_integrity -v`, and the script output for combined bootstrap paths
- Expected failure modes: stale claims about detached HEAD or handoff, script help text drifting from docs, combined bootstrap flow failing to create or validate a packet, or app-action guidance implying an undocumented config surface

## Affected Surfaces

- `README.md`
- `.codex/README.md`
- `docs/codex-app-workflow.md`
- `docs/worktree-protocol.md`
- `docs/execution/tasks/README.md`
- `docs/workflow-v2-design.md`
- `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md`
- `scripts/workflow/setup-worktree.sh`
- `scripts/workflow/validate-worktree.sh`
- `tests/test_workflow_integrity.py`

## Milestones And Review Loops

1. [x] Refresh the Phase 4 packet and verify current Codex app behavior against official docs.
2. [x] Tighten the docs so Local versus Worktree versus Automation-on-Worktree, branch discipline, handoff, and local-environment guidance are practical and current.
3. [x] Refine the bootstrap scripts and task-packet instructions for safer new-worktree setup.
4. [x] Run workflow checks and targeted tests, then refresh closeout artifacts with exact evidence and caveats.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: `planner`, `clean_slate_reviewer`, `architecture_reviewer`, `qa_reviewer`, `code_reviewer`, `docs_researcher`, and `context_keeper` in a normal run; this slice records `single-thread fallback`
- Useful slash commands: `/status`, `/debug-config`, `/plan`, `/review`, `/diff`, `/compact`, and `/resume`
- Suggested branch: `codex/workflow-v2-phase-4`
- Suggested worktree: `../worktrees/workflow-v2-phase-4`
- Handoff or resume note: use this packet as canonical continuity; the actual current branch is `codex/workflow-v2-review`, so treat the suggested branch name as the protocol target for a clean follow-up run

## Validation Strategy

- Workflow gate commands:
  - `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-phase-4`
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-4`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-4`
- Targeted automated proof:
  - `python3 -m unittest tests.test_workflow_integrity -v`
- Happy path:
  - the combined bootstrap flow can prepare a task packet, structural validation passes, and the docs describe a realistic Codex app worktree flow
- Edge or regression coverage:
  - detached-head worktrees are called out instead of being mistaken for branch-backed tasks
  - ignored scratch is clearly treated as non-handoff-safe
  - local versus worktree automation guidance warns about modifying files under active local edit
  - the repo still avoids inventing a checked-in local-environment filename without source support

## Docs, Rollout, And Deferred Impact

- This slice will update maintainer-facing workflow docs, Codex app docs, ADR-0004, and integrity tests because the repo's operational contract changes.
- No `CHANGELOG.md` update is expected because the repo does not use one as the active release-history surface.
- If future official Codex docs publish a stable local-environment config filename or schema, that should return as a follow-up slice instead of being guessed now.

## Resume Guide

- Start with `docs/execution/tasks/workflow-v2-phase-4/working-memory.md` and this plan.
- Then inspect `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, `.codex/README.md`, `README.md`, `docs/execution/tasks/README.md`, `scripts/workflow/setup-worktree.sh`, `scripts/workflow/validate-worktree.sh`, `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md`, and `tests/test_workflow_integrity.py`.
- Current-source facts already verified for this slice: local-environment setup scripts run automatically for new worktrees, actions appear in the top bar and run in the integrated terminal, fresh worktree threads start in detached HEAD, handoff uses Git operations, Git only allows a branch to be checked out in one place at a time, ignored files do not move with handoff, and automations can run either in Local or a dedicated background worktree.
