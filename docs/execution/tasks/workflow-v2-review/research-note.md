# Research Note

## Trigger And Question

- Task ID: `workflow-v2-review`
- Trigger category: workflow-contract change and testing-strategy uncertainty
- Question: What is the exact fresh repo-bootstrap blocker, and what is the smallest coherent fix that keeps the documented worktree flow honest without widening repo-kit packaging?
- Why this matters: the branch was otherwise at closeout, so the fix needed to be surgical and truthful rather than a redesign.

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `scripts/workflow/setup-worktree.sh` | local bootstrap script | `2026-04-04` | Confirmed the hard requirement on `tests/test_workflow_integrity.py`. |
| `scripts/workflow/run-repo-tests.sh` | local repo-test helper | `2026-04-04` | Confirmed the assumption that a bootstrapped repo has a `tests/` unittest directory. |
| `scripts/package_manager.py` | local repo-kit lifecycle surface | `2026-04-04` | Confirmed repo-kit `init` copies workflow surfaces but does not install repo-local workflow tests. |
| `README.md`, `.codex/README.md`, `docs/worktree-protocol.md`, and `docs/codex-app-workflow.md` | local workflow guidance | `2026-04-04` | Confirmed the documented next-step flow still teaches `setup-worktree.sh` as the standard bootstrap step. |
| `tests/test_package_manager.py` and `tests/test_workflow_integrity.py` | local regression coverage | `2026-04-04` | Confirmed the existing tests did not yet cover the exact fresh bootstrapped repo path. |
| fresh temp-repo repro under `/tmp/workflow-v2-fresh-repro.AIFwH0/repo` | live branch behavior | `2026-04-04` | Confirmed the blocker before the fix and the corrected path after the fix. |
| `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md` and `docs/adr/ADR-0011-repo-workflow-kit-lifecycle.md` | decision history | `2026-04-04` | Confirmed the smallest coherent fix should stay inside the accepted worktree and repo-kit model. |

## Findings

Verified:
- Exact root cause:
  - `setup-worktree.sh` hard-required `tests/test_workflow_integrity.py`
  - repo-kit `init` does not guarantee that file in target repos
  - `run-repo-tests.sh` also assumed a `tests/` unittest surface that a fresh bootstrapped repo may not have yet
- The blocker was therefore both a bootstrap-script contract mismatch and a repo-test-helper contract mismatch.
- Shipping workflow-test files into target repos was not required to make the flow truthful.
- The smallest coherent fix was:
  - remove the hard workflow-test requirement from `setup-worktree.sh`
  - keep `setup-worktree.sh` lightweight
  - keep `run-repo-tests.sh`, but make it report a clean skip when no `tests/` directory or matching `test_*.py` files exist yet
  - update the worktree docs so they teach that helper honestly for fresh repos

Inferred:
- The docs were not broadly wrong about the worktree flow itself; they were wrong about one hidden assumption behind that flow.
- A real temp-repo repro is the right proof level for future repo-kit or worktree bootstrap changes, because unit tests alone did not catch this exact mismatch soon enough.

## Plan Impact

- Plan change required: yes
- Sections refreshed in `plan.md`: objective, success criteria, affected surfaces, validation strategy, and milestone checklist
- Validation or proof impact: add the fresh temp-repo bootstrap repro, targeted regression tests for the missing-`tests/` path, and rerun the required branch workflow gates plus full unittest discovery

## ADR Impact

- ADR required or updated: no new ADR
- Paths checked: `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md` and `docs/adr/ADR-0011-repo-workflow-kit-lifecycle.md`
- Decision state: both remain `accepted` and still fit the chosen fix

## Open Questions

Pending:
- No blocker-level design question remains open after this fix.
- The older deferred `upgrade` pruning question remains unrelated backlog, not part of this blocker.
