# Test Report

## Execution Context

- Task ID: `workflow-v2-install-bridge`
- Execution packet: top-level `docs/execution/*.md` packet for this single local slice
- Branch or worktree: `codex/workflow-v2`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `python3 -m unittest tests.test_package_manager -v` | Run the package-manager suite, including the new legacy-bridge migration coverage. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity -v` | Verify repo docs, install bridge contract, and workflow-surface coherence. | `passed` |
| `python3 -m unittest tests.test_workflow_enforcement -v` | Recheck the workflow guard suite after the install-phase changes. | `passed` |
| `./scripts/workflow/preflight.sh` | Verify the active top-level packet passes strict non-trivial preflight. | `passed` |
| `./scripts/workflow/audit-workflow.sh` | Verify the current packet and working tree pass the advisory audit cleanly. | `passed` |
| `./scripts/workflow/commit-check.sh` | Verify the staged commit gate is healthy for the current repo state. | `passed` |
| `./scripts/workflow/ship-check.sh` | Verify the active top-level packet passes the final ship gate. | `passed` |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Run the full repo suite through the canonical repo-level command. | `passed` |

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Fresh full installs create the canonical Workflow V2 helper files and config tables | package-manager behavior test | `tests/test_package_manager.py` | `passed` |
| Reinstalling over a legacy bridge migrates managed helper files and config tables to canonical names | package-manager behavior test | `tests/test_package_manager.py` | `passed` |
| Reinstall after migration still preserves uninstall safety and user-owned backups | package-manager behavior test | `tests/test_package_manager.py` | `passed` |
| Repo docs and install spec describe the canonical full-install helper set instead of the legacy bridge-only set | repo contract test | `tests/test_workflow_integrity.py` | `passed` |
| Workflow guard and workflow scripts still pass after the install-phase changes | guard suite and workflow scripts | `tests/test_workflow_enforcement.py` plus `scripts/workflow/*.sh` | `passed` |
| The full repo suite still passes after the install-bridge slice | repo suite | `python3 -m unittest discover -s tests -p 'test_*.py'` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| A fresh full install wires the canonical Workflow V2 helper names instead of the legacy bridge-only names | updated package spec, packaged workflow fragment, and `PackageManagerTests.test_install_into_empty_home_creates_managed_layout` | `passed` | none |
| Reinstalling over an older install safely removes stale managed helper files and config tables | `PackageManagerTests.test_upgrade_from_legacy_bridge_migrates_to_canonical_helpers` | `passed` | none |
| Uninstall still restores or preserves user-owned state correctly after the migration | package-manager uninstall coverage, including the upgraded legacy-bridge test and the personal-defaults test | `passed` | none |
| The README truthfully documents clone-and-install and upgrade behavior for GitHub users | updated docs plus `WorkflowIntegrityTests.test_repo_docs_make_repo_scoped_codex_primary_and_global_install_a_bridge` | `passed` | none |
| The full repo suite still passes after the install-bridge changes | workflow scripts and full unittest suite | `passed` | none |

## Evidence

Verified:
- `python3 -m unittest tests.test_package_manager -v` passed 10 tests.
- `python3 -m unittest tests.test_workflow_integrity -v` passed 12 tests.
- `python3 -m unittest tests.test_workflow_enforcement -v` passed 9 tests.
- `./scripts/workflow/preflight.sh` passed on the active top-level packet.
- `./scripts/workflow/audit-workflow.sh` passed on the active top-level packet.
- `./scripts/workflow/commit-check.sh` passed on the active top-level packet.
- `./scripts/workflow/ship-check.sh` passed on the active top-level packet.
- `python3 -m unittest discover -s tests -p 'test_*.py'` passed 31 tests in 3.621 seconds.

## Rollback And Observability Checks

Verified:
- Rollback for this slice is package-level: revert the install spec, packaged workflow fragment, package-manager migration logic, ADR-0008, and the related docs and tests together if the migration proves unsafe.
- The stop condition for merge or completion is disagreement between package tests, workflow scripts, and the repo-wide suite about install, reinstall, or uninstall behavior.
- The main observable signals for this slice are the package-manager tests, the workflow scripts, and the full repo test run.

## Coverage Gaps And Follow-Ups

Pending:
- The recurring-audit path is still documented and locally tested, but not yet exercised through a real scheduled Codex automation.
