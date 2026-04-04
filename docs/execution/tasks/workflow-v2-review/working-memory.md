# Working Memory

## Task Snapshot

- Task ID: `workflow-v2-review`
- Task: clear the final fresh-repo bootstrap blocker so repo-kit `init` plus the documented next-step worktree flow is honest end to end
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: blocker fixed, proof refreshed, and packet ready for final merge audit
- Isolation mode: `single-thread fallback` in the main write lane because helper delegation is not allowed in this session
- Execution packet: `docs/execution/tasks/workflow-v2-review`
- Worktree or branch: `codex/workflow-v2-review`
- Last updated: `2026-04-04`

## Tier Entry Rationale

Verified:
- The blocker sits on repo bootstrap, worktree onboarding, and repo-test helper behavior.
- The slice remains `T2` because it changes workflow-control surfaces and maintainer-facing guidance.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | The blocker fix is still `T2` workflow work. |
| Plan Acceptance | `passed` | The accepted plan is now focused on the fresh bootstrap blocker, not the older closeout-only packet. |
| Challenge | `passed` | Same-thread challenge confirmed the issue is both the hard setup requirement and the repo-test helper assumption; `single-thread fallback` remains recorded honestly. |
| Architecture | `passed` | Existing ADR-0004 and ADR-0011 still cover the chosen direction; no new design reopen was needed. |
| Execute Slice | `passed` | `setup-worktree.sh`, `run-repo-tests.sh`, docs, and regression tests were updated in one small slice. |
| Prove And Review | `passed` | Targeted tests, fresh temp-repo repro, the five required workflow gates, and full unittest discovery all passed on the corrected packet state. |
| Merge And Completion | `passed` | The blocker is cleared, the branch proof is current, and the packet now matches the fixed behavior. |

## Current Milestone

Verified:
- Exact root cause confirmed:
  - `scripts/workflow/setup-worktree.sh` hard-required `tests/test_workflow_integrity.py`
  - repo-kit `init` does not install that test surface in target repos
  - `scripts/workflow/run-repo-tests.sh` also assumed a repo-local `tests/` unittest directory that a fresh bootstrapped repo may not have yet
- Chosen fix:
  - remove the hard workflow-test requirement from `setup-worktree.sh`
  - keep `setup-worktree.sh` lightweight
  - keep `run-repo-tests.sh` in the workflow surface, but make it report a clean skip when no `tests/` directory or matching `test_*.py` files exist yet
  - update the worktree docs and script next-step text so the repo-test helper is taught as optional for fresh repos
- Fresh temp-repo proof already passed through:
  - `init`
  - `setup-worktree.sh`
  - `init-task-packet.sh`
  - `validate-worktree.sh`
  - `doctor`
  - `run-repo-tests.sh` with a clean skip
- Targeted regression tests already passed for the blocker fix.
- Required branch validation also passed:
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-review`
  - `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-review`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-review`
  - `./scripts/workflow/commit-check.sh --task-id workflow-v2-review`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-review`
  - `python3 -m unittest discover -s tests -p 'test_*.py'`

## Milestone Continuation

- Continue building on this milestone: no
- Why: the blocker fix, validation, and closeout packet refresh are complete
- Required reopen before continuing: reopen Gate 1 or Gate 3 only if the final branch gates expose a broader workflow mismatch

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Remove the `tests/test_workflow_integrity.py` bootstrap requirement from `setup-worktree.sh`. | Repo-kit bootstrap does not promise that file, so keeping it required made the documented flow dishonest. | `accepted` | this packet's `test-report.md` |
| Keep `setup-worktree.sh` lightweight instead of packaging workflow tests into target repos. | The blocker is a contract mismatch, not missing productization. Shipping repo-specific test files would widen the repo-kit surface for little gain. | `accepted` | `docs/adr/ADR-0011-repo-workflow-kit-lifecycle.md` |
| Keep `run-repo-tests.sh`, but make it skip cleanly when the repo has no unittest surface yet. | The helper remains useful where the surface exists, and a truthful skip is the smallest coherent fix for fresh repos. | `accepted` | this packet's `test-report.md` |
| Update only the docs that directly teach the fresh worktree flow. | The blocker lives in the worktree and Codex app workflow surfaces, so broader doc churn would add noise. | `accepted` | `docs/worktree-protocol.md`, `docs/codex-app-workflow.md` |
| Use session-local fallback instead of helper delegation. | The session rules do not allow delegated helper lanes unless the user explicitly asks for sub-agents. | `accepted` | waiver below |

## Drift And Replan

- Current drift class: `minor`
- Why this drift class fits: the branch closeout had to reopen for one real blocker, but the fix stayed inside the accepted workflow-v2-review surface and did not reopen broader design choices
- Trigger for the last replan: final merge audit found the fresh repo-bootstrap blocker after the earlier closeout packet had already been marked complete
- Reopened gate during this pass: `Gate 1 - Plan Acceptance`, `Gate 4 - Execute Slice`, and `Gate 5 - Prove And Review`
- Replan action taken: narrow the slice to the concrete blocker, fix the smallest coherent contract mismatch, and rerun the required evidence

## Blockers And Waivers

Pending:
- Blocker: none
  Impact: none
  Next action: hand the branch to final merge audit

- Waiver:
  Waiver ID: `WF-SINGLE-THREAD-REPO-LIFECYCLE`
  Gate: `Gate 2 - Challenge`, `Gate 5 - Prove And Review`, `Gate 6 - Merge And Completion`
  Why: this session does not allow helper delegation unless the user explicitly asks for sub-agents
  Risk accepted: confidence comes from direct repros, targeted tests, full-suite reruns, and doc review, not from a fresh isolated helper lane
  Review by: workflow owner

## Next Steps

1. Share the exact blocker root cause, fix, files, commands, and outcomes.
2. Point final merge audit at the refreshed packet and the corrected fresh temp-repo repro.
3. Reopen only if merge audit finds a broader workflow-contract mismatch.

## Resume Here

- Start with: `scripts/workflow/setup-worktree.sh` and `scripts/workflow/run-repo-tests.sh`
- Then check: `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, `tests/test_package_manager.py`, and `tests/test_workflow_integrity.py`
