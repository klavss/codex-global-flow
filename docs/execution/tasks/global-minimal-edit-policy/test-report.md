# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `global-minimal-edit-policy`
- Execution packet: `docs/execution/tasks/global-minimal-edit-policy/`
- Branch or worktree: `codex/global-minimal-edit-policy`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/preflight.sh --task-id global-minimal-edit-policy` | Prove the `T2` packet and ADR are ready before broad implementation and again after the prompt edits landed. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity tests.test_package_manager` | Prove the prompt surfaces, installer, and integrity contract stay aligned after the policy rollout. | `passed` |
| `python3 scripts/package_manager.py install --source /Users/klavss/codex-global-flow --profile full --dry-run --yes` | Verify the managed-home rollout path and target set before touching live managed state. | `passed` |
| `python3 scripts/package_manager.py install --source /Users/klavss/codex-global-flow --profile full --yes` | Refresh the live managed `~/.codex` surfaces from the updated packaged source. | `passed` |
| `sed -n '1,220p' ~/.codex/AGENTS.md` | Confirm the live managed AGENTS file now contains the new `## Editing Policy` section. | `passed` |
| `codex exec -C /var/folders/21/4gmmpbgx1dd8t9tw07twxg300000gn/T/tmp.HJPf9m1Wzn --full-auto --color never "Edit sample.txt: add the line 'bravo' immediately after 'beta'. Keep every other line verbatim and make the smallest possible diff. Do not create any extra files."` | Smoke-test the fresh managed global guidance in a temporary git repo. | `passed` |
| `./scripts/workflow/audit-workflow.sh --task-id global-minimal-edit-policy` | Confirm the active packet stayed current during closeout. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id global-minimal-edit-policy` | Prove the final `T2` packet is ship-ready under the repo-owned gate. | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: the packaged portable global AGENTS prompt, the repo and packaged `implementation_worker` prompts, one new ADR, and the focused integrity and installer tests
- Chosen test level: repo integration plus one live managed-install check and one fresh Codex smoke test
- Why this level is enough: the main risk is prompt-surface drift or a mismatch between the packaged source, the installer path, and the live managed home state
- Happy path covered: the new policy appears in the packaged and installed AGENTS surface, the worker prompts include the new rules, tests pass, and a fresh Codex run makes a localized patch edit
- Edge, failure, or regression covered: root `AGENTS.md` stays untouched, no hooks or config files are modified, the live install uses the supported package-manager path, and the smoke test preserved unrelated lines verbatim

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| The packaged global AGENTS surface contains the new minimal-edit policy markers | repo integration | `tests.test_workflow_integrity` plus direct file diff | `passed` |
| The repo and packaged `implementation_worker` prompts stay aligned after the new rules are added | repo integration | equality check already present in `WorkflowIntegrityTests.test_packaged_portable_agents_match_repo_contract_without_repo_only_leakage` | `passed` |
| The managed install propagates the new policy into `~/.codex/AGENTS.md` | live install | `install --dry-run`, `install --yes`, and `sed -n '1,220p' ~/.codex/AGENTS.md` | `passed` |
| A fresh Codex run makes a localized in-place edit rather than a broad rewrite | smoke test | temporary git repo diff showed a one-line addition and the fresh run reported `apply_patch` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| The portable global AGENTS surface contains the exact minimal-edit policy text in the right section boundary. | file diff, `WorkflowIntegrityTests.test_root_agents_and_install_bridge_share_the_repo_first_contract`, and live `sed -n '1,220p' ~/.codex/AGENTS.md` | `passed` | none |
| Both implementation-worker prompts contain the new in-place-edit rules and remain byte-for-byte aligned. | file diff plus `WorkflowIntegrityTests.test_packaged_portable_agents_match_repo_contract_without_repo_only_leakage` and `test_repo_scoped_agent_files_are_narrow_and_guarded` | `passed` | none |
| The targeted tests prevent prompt-surface drift. | `python3 -m unittest tests.test_workflow_integrity tests.test_package_manager` | `passed` | none |
| The managed home install picks up the new policy through the supported installer path. | install dry-run, live install, live AGENTS check, and fresh `codex exec` smoke test | `passed` | none |

## Evidence

Verified:
- The `T2` packet passed preflight before and after the main edits.
- The targeted workflow and package-manager tests passed.
- The live managed `~/.codex/AGENTS.md` now includes the full `## Editing Policy` section.
- A fresh `codex exec` run in a temporary git repo reported an `apply_patch` step and produced a one-line diff that preserved every unrelated line.

## Rollback And Observability Checks

Verified:
- The rollback path stays coherent because the prompt-surface edits, tests, ADR, and live reinstall all move together.
- The main observability signals for this slice are preflight output, targeted unittest output, install output, live `~/.codex/AGENTS.md` contents, and the fresh `codex exec` smoke-test diff.

## Coverage Gaps And Follow-Ups

Pending:
- The smoke test is intentionally narrow and uses one temporary text file; it proves the guidance can influence a fresh run, but it does not guarantee every future task will always avoid broad rewrites.
- This slice does not add hard enforcement. If future Codex releases expose reliable hook coverage for patch edits, that should be evaluated in a separate follow-up.
