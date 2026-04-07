# Test Report

## Execution Context

- Task ID: `minimize`
- Execution packet: `docs/execution/tasks/minimize/`
- Branch or worktree: `codex/minimize`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `python3 scripts/workflow/repo_kit.py doctor` | Baseline-check the repo workflow kit before cleanup started. | `passed` |
| `./scripts/workflow/validate-worktree.sh --task-id minimize` | Baseline-check the current worktree before the packet existed. | `failed` because `working-memory.md` was missing in the new task packet |
| `./scripts/workflow/preflight.sh --task-id minimize` | Baseline-check pre-implementation gating before the packet existed. | `failed` because the active packet and plan were still templates or missing |
| `./scripts/workflow/run-repo-tests.sh` | Capture the pre-cleanup test baseline. | `passed` with 54 tests |
| `./scripts/workflow/validate-worktree.sh --task-id minimize` | Recheck the worktree after the packet and ADR were refreshed. | `passed` |
| `./scripts/workflow/preflight.sh --task-id minimize` | Recheck the T2 packet gate before broad edits. | `passed` |
| `python3 scripts/workflow/repo_kit.py doctor` | Validate the current repo after the Workflow V1 reset landed. | `passed` |
| `./scripts/workflow/run-repo-tests.sh` | Run the smaller contract suite after the reset landed. | `passed` with 11 tests |
| temp-repo bootstrap smoke | Bootstrap a fresh Git repo, run `repo_kit.py doctor`, then start `smoke-task` with `setup-worktree.sh --validate`. | `passed` |
| canonical-surface stale-reference grep | Verify the surviving docs, `.codex`, skills, and scripts do not point back to removed bridge or fallback surfaces. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id minimize` | Run the final closeout gate on the live packet. | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: whole workflow contract, docs, bootstrap scripts, `.codex`, skills, and test suite
- Chosen test level: focused repo contract tests plus script-level smoke tests
- Why this level is enough: the cleanup is about control surfaces and bootstrap behavior, so the strongest proof is behavior at the boundary rather than many duplicate text assertions
- Happy path covered: repo bootstrap, task-packet bootstrap, preflight, ship-check, and current repo health
- Edge, failure, or regression covered: missing packet state, stale references to deleted surfaces, and temp-repo bootstrap behavior after the bridge is removed

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Baseline repo tests passed before cleanup. | repo | `./scripts/workflow/run-repo-tests.sh` | `passed` |
| Baseline packet validation correctly failed before the packet was refreshed. | script | `./scripts/workflow/validate-worktree.sh --task-id minimize` | `passed` |
| Baseline preflight correctly failed before the packet was refreshed. | script | `./scripts/workflow/preflight.sh --task-id minimize` | `passed` |
| The refreshed packet passes validation and preflight before broad edits start. | script | `./scripts/workflow/validate-worktree.sh --task-id minimize` and `./scripts/workflow/preflight.sh --task-id minimize` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| The repo has one clear human-facing front door. | `README.md`, `AGENTS.md`, `docs/workflow.md`, and `docs/task-packets.md` | `passed` | none |
| The only non-trivial execution-memory model is `docs/execution/tasks/<task-id>/`. | delete sweep plus canonical-surface stale-reference grep | `passed` | none |
| Repo bootstrap is honest and minimal. | `repo_kit.py` doctor, contract tests, and temp-repo bootstrap smoke | `passed` | none |
| The surviving `.codex` and skill surfaces match the lighter workflow. | contract tests and canonical-surface stale-reference grep | `passed` | none |
| Deterministic quality gates stay strong but smaller. | `preflight`, `ship-check`, `workflow_guard.py`, and the smaller contract suite | `passed` | none |

## Evidence

Verified:
- The repo now passes its lean doctor, packet validation, preflight, and replacement test suite.
- A fresh temp repo also bootstraps cleanly, passes doctor, and creates a real task packet through the canonical start command.
- The canonical docs and scripts no longer point back to the removed bridge or fallback surfaces.

## Rollback And Observability Checks

Verified:
- The rollback path is still Git-level at this stage because no destructive external action has happened.
- The most useful signals remain script success, repo tests, and stale-reference scans.

## Coverage Gaps And Follow-Ups

Pending:
- No remaining proof gaps.
