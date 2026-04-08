# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `clean-slate-gate`
- Execution packet: `docs/execution/tasks/clean-slate-gate/`
- Branch or worktree: `codex/clean-slate-gate`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/validate-worktree.sh --task-id clean-slate-gate` | confirm branch naming and packet wiring are still valid | `passed` |
| `./scripts/workflow/preflight.sh --task-id clean-slate-gate` | verify the live `T2` packet is ready with explicit clean-slate status | `passed` |
| `python3 scripts/workflow/repo_kit.py doctor` | verify the lean repo-kit contract still holds after the workflow change | `passed` |
| `./scripts/workflow/run-repo-tests.sh` | run repo contract and workflow guard tests, including the new clean-slate case | `passed` |
| `./scripts/workflow/ship-check.sh --task-id clean-slate-gate` | confirm final review, test, ADR, and rollout evidence are ready for closeout | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: workflow policy, workflow docs, packet templates, the main BotBrigade skills, ADRs, guard logic, and tests
- Chosen test level: repo integration plus targeted guard tests
- Why this level is enough: the behavior crosses docs, packet structure, and the script gate that enforces the workflow contract
- Happy path covered: yes
- Edge, failure, or regression covered: yes

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| ready `T2` packet with explicit clean-slate status passes the live guard | integration | `./scripts/workflow/preflight.sh --task-id clean-slate-gate` | `passed` |
| `T2` packet with pending clean-slate status is rejected | automated integration | `tests/test_workflow_guard.py::test_preflight_requires_explicit_t2_clean_slate_status` via `./scripts/workflow/run-repo-tests.sh` | `passed` |
| lean repo contract remains intact after the workflow change | automated contract plus direct health check | `python3 scripts/workflow/repo_kit.py doctor` and `tests/test_repo_contract.py` via `./scripts/workflow/run-repo-tests.sh` | `passed` |
| final workflow closeout evidence is complete | integration | `./scripts/workflow/ship-check.sh --task-id clean-slate-gate` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| workflow docs and skills state the stronger clean-slate rule clearly | doc diff plus `./scripts/workflow/run-repo-tests.sh` | `passed` | none |
| packet templates require explicit clean-slate fields | template diff plus `./scripts/workflow/preflight.sh --task-id clean-slate-gate` | `passed` | none |
| `preflight` blocks missing or pending `T2` clean-slate status | new guard test plus live `preflight` run | `passed` | none |
| the change stays lean and repo-first | `python3 scripts/workflow/repo_kit.py doctor` plus `tests/test_repo_contract.py` via `./scripts/workflow/run-repo-tests.sh` | `passed` | none |

## Evidence

Verified:
- The live `T2` packet passes `preflight` with explicit clean-slate waiver state.
- Repo tests pass with the new guard case in place.
- The repo kit doctor still reports the lean Workflow V1 contract as intact.

## Rollback And Observability Checks

Verified:
- Rollback remains a straightforward revert of this slice.
- The main observability signals are unexpected `preflight` failures, repo test regressions, or confusion around the new clean-slate fields.

## Coverage Gaps And Follow-Ups

Pending:
- No additional product-facing gaps remain.
- Residual review-independence risk is tracked in `review-report.md` under `WF-SINGLE-THREAD`.
