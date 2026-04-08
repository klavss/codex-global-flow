# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Add an opt-in co-op truth mode to the repo kit so shared repos can treat remote trunk as code truth while solo repos keep the lean default.

## Tier And Entry Check

- Task ID: `co-op-truth-mode`
- Selected tier: `T2`
- Why this tier: the change alters the bootstrap contract, the workflow guard behavior, and the operator guidance
- Why a lower tier is not enough: shared-state enforcement and rollback expectations need an ADR and explicit proof
- Owner: main Codex write lane
- Isolation expectation: one owner with read-only review expectations noted, but `single-thread fallback` for this run
- Execution packet: `docs/execution/tasks/co-op-truth-mode/`

## Accepted Execution Brief

Verified:
- Introduce a repo-local collaboration profile, add a lightweight sync audit helper, enforce Git sync pressure only in `co-op` mode, update the packet template and workflow docs, and prove the behavior with repo-kit and workflow-guard tests.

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
| Repo bootstrap can declare `solo` or `co-op` without turning every repo into a shared-state workflow | `tests/test_repo_kit.py`, `docs/workflow.md`, and `.codex/workflow.toml` | repo-kit refresh silently resets a repo-local collaboration choice | owner | `passed` |
| `co-op` mode adds start and end sync pressure against remote trunk | `tests/test_workflow_guard.py`, `scripts/workflow/sync_check.py`, and `scripts/workflow/workflow_guard.py` | dirty starts or stale task branches still slip through `preflight` or `ship-check` | owner | `passed` |
| The docs and packet model explain when to use the stronger mode and when not to | `AGENTS.md`, `docs/workflow.md`, `docs/task-packets.md`, and `docs/execution/templates/working-memory.md` | solo repos inherit extra ceremony without clear value | owner | `passed` |

## Constraints And Assumptions

Verified:
- Keep the workflow lean and repo-agnostic.
- Do not require GitHub or deploy truth checks for every repo.

Inferred:
- Deploy truth can only be partly automated in a portable way, so the first version should accept explicit deploy audit inputs instead of provider-specific integrations.

## Non-Goals

- Do not build direct Render or Vercel API integrations in this slice.
- Do not create a second workflow track or a new docs tree.
- Do not make `co-op` mode the default for every repo.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not applicable | none | owner | `done` |
| major architecture decision | the workflow contract is changing | local ADR and workflow docs | owner | `done` |
| performance-sensitive work | not applicable | none | owner | `done` |
| security-sensitive work | low impact in this slice | none | owner | `done` |
| migration or data-model change | repo bootstrap adds repo-local workflow config | local repo-kit behavior | owner | `done` |
| testing-strategy uncertainty | guard behavior and bootstrap behavior need regression proof | local repo tests | owner | `done` |
| UX, DX, or operator-surface choice | operator-facing commands and docs are changing | local workflow docs | owner | `done` |
| Codex capability or tooling behavior | repo-kit and workflow guard behavior are changing | local scripts and tests | owner | `done` |
| unknown or evolving domain | not applicable | none | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize it here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: workflow-contract and guard-behavior changes
- Stable boundaries or invariants: one owner in the write lane, task packets remain the process truth, and solo repos keep the lean default
- Rejected options worth recording: force shared-state checks on every repo; treat local branches as equal truth sources; add provider-specific deploy integrations immediately
- Compatibility, migration, or control-surface constraints: existing repos must keep working with `solo` defaults, and repo-local workflow config must survive kit refreshes

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this task changes the workflow contract around source-of-truth enforcement
- Path: `docs/adr/ADR-0003-co-op-trunk-truth-mode.md`
- Status: `accepted`
- Decision owner: owner

## Clean-Slate Challenge Gate

- Clean-slate review required: yes
- Why: workflow-contract changes should face challenge pressure before they spread into new repos
- Clean-slate reviewer lane: `single-thread fallback`
- Clean-slate status: `waived`
- Clean-slate evidence: the change stayed lean, kept `solo` as default, and gained regression coverage before closeout
- Clean-slate waiver ID: `WF-SINGLE-THREAD`
- Clean-slate residual risk: lower review independence on the protocol design itself

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: repo maintainer
- Rollback action: revert the co-op mode contract, remove the sync helper, and restore the previous packet template and docs
- Reversibility limits: bootstrapped repos may keep `.codex/workflow.toml`, but the contract and guard behavior stay reversible through Git
- Stop condition: hold rollout if solo repo bootstrap becomes noisier or if co-op refreshes reset repo-local collaboration settings
- Observability signals to watch: repo-kit doctor output, `WF-SYNC-*` failures, and repo-test coverage around co-op bootstrap and stale-branch detection
- Expected failure modes: wrong trunk name, missing shared remote, dirty start, stale feature branch, or a checked deploy that still points outside trunk

## Affected Surfaces

- `AGENTS.md`
- `.codex/workflow.toml`
- `.agents/skills/botbrigade/SKILL.md`
- `docs/workflow.md`
- `docs/task-packets.md`
- `docs/execution/templates/working-memory.md`
- `docs/adr/ADR-0003-co-op-trunk-truth-mode.md`
- `scripts/workflow/repo_kit.py`
- `scripts/workflow/setup-worktree.sh`
- `scripts/workflow/validate-worktree.sh`
- `scripts/workflow/workflow_guard.py`
- `scripts/workflow/sync-check.sh`
- `scripts/workflow/sync_check.py`
- `tests/test_repo_contract.py`
- `tests/test_repo_kit.py`
- `tests/test_workflow_guard.py`

## Milestones And Review Loops

1. [x] Define the opt-in co-op truth model and where it lives in the repo kit.
2. [x] Add the sync helper plus narrow guard enforcement.
3. [x] Update bootstrap, docs, ADR, and packet template surfaces.
4. [x] Prove the behavior with repo tests and refresh closeout notes.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main thread
- Recommended repo `.codex` helpers: `planner`, `clean_slate_reviewer`, `qa_reviewer`, `code_reviewer`
- Useful slash commands: none
- Suggested branch: `codex/co-op-truth-mode`
- Suggested worktree: `../worktrees/co-op-truth-mode`
- Handoff or resume note: start with the ADR, then the sync helper and tests, then confirm the docs still tell the same story

## Validation Strategy

- Run `./scripts/workflow/run-repo-tests.sh`.
- Cover bootstrap behavior for default and `co-op` modes.
- Cover `preflight` failure for dirty start-of-session state in `co-op` mode.
- Cover `ship` failure when a task branch is stale against the latest remote trunk in `co-op` mode.

## Docs, Rollout, And Deferred Impact

- Update `AGENTS.md`, `docs/workflow.md`, `docs/task-packets.md`, the BotBrigade skill, the ADR set, and the active release-rollout note.
- No backlog item is needed right now; provider-specific deploy checks stay deferred on purpose.

## Resume Guide

- The important contract is: `solo` stays default, `co-op` is opt-in, remote trunk becomes code truth in `co-op`, and deploy checks stay explicit and lightweight.
