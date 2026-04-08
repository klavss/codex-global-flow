# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `co-op-truth-mode`
- Execution packet: `docs/execution/tasks/co-op-truth-mode/`
- Branch or worktree: `codex/clean-slate-gate`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/run-repo-tests.sh` | run the repo contract, bootstrap, and workflow-guard suite after the co-op mode change | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: repo bootstrap, workflow guard behavior, docs, packet template, and ADR surfaces
- Chosen test level: integration-heavy repo tests
- Why this level is enough: the risky behavior lives in cross-file workflow scripts and Git interactions, not isolated pure functions
- Happy path covered: repo bootstrap still passes for the lean default and can also enable `co-op`
- Edge, failure, or regression covered: dirty co-op start and stale co-op task branch both fail as intended

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| default repo-kit bootstrap still creates the lean kit cleanly | integration | `tests/test_repo_kit.py` | `passed` |
| repo-kit can enable `co-op` and persist the collaboration profile | integration | `tests/test_repo_kit.py` | `passed` |
| `preflight` blocks a dirty start in `co-op` mode | integration | `tests/test_workflow_guard.py::test_preflight_requires_clean_checkout_in_coop_mode` | `passed` |
| `ship` blocks a stale task branch in `co-op` mode | integration | `tests/test_workflow_guard.py::test_ship_check_fails_when_branch_is_stale_in_coop_mode` | `passed` |
| the repo contract still recognizes the canonical surviving surfaces | integration | `tests/test_repo_contract.py` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| bootstrap supports `solo` and `co-op` without extra repo sprawl | `tests/test_repo_kit.py`, `.codex/workflow.toml`, `docs/workflow.md` | `passed` | none |
| shared repos get sync pressure against remote trunk | `tests/test_workflow_guard.py`, `scripts/workflow/sync_check.py`, `scripts/workflow/workflow_guard.py` | `passed` | deploy truth still relies on explicit audit input |
| the operator docs and packet model explain the new mode clearly | doc diff plus repo contract tests | `passed` | none |

## Evidence

Verified:
- The repo test suite passed after the workflow-contract change, including new co-op bootstrap and stale-state coverage.

## Rollback And Observability Checks

Verified:
- The ADR, rollout note, and workflow docs all point at `WF-SYNC-*` failures and repo-kit output as the main signals to watch.

## Coverage Gaps And Follow-Ups

Pending:
- The portable helper supports checked deploy branch and SHA inputs, but this slice does not yet prove a provider-specific Render or Vercel integration path.
