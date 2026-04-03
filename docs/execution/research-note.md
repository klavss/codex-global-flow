# Research Note

## Trigger And Question

- Task ID: `workflow-v2-phase-1-artifacts`
- Trigger category: workflow-contract and migration-surface audit
- Question: Which live repo surfaces still conflict with the canonical tracked-artifact model, and what compatibility shims must remain after Phase 1?
- Why this matters: The repo already has `docs/execution/` and `docs/adr/`, but the live contract is only trustworthy if docs, scripts, tests, and shims all point to the same durable memory model.

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `AGENTS.md` | local workflow contract | `2026-04-03` | Already points at tracked execution docs as canonical shared memory. |
| `README.md` | local user and maintainer docs | `2026-04-03` | Mostly aligned, but still needed stronger operational artifact guidance. |
| `docs/execution/**` | local tracked artifact docs | `2026-04-03` | Structure already exists, but the active packet and templates needed tightening. |
| `.agents/skills/botbrigade/**` | local skill and prompt contract | `2026-04-03` | Repo skill is mostly aligned, but references still needed sharper operational wording. |
| `scripts/workflow/*.sh` and `scripts/workflow/workflow_guard.py` | local enforcement and bootstrap logic | `2026-04-03` | Setup and validation paths still left small gaps around scratch behavior and packet integrity. |
| `tests/test_workflow_integrity.py` and `tests/test_workflow_enforcement.py` | local proof surfaces | `2026-04-03` | Existing tests cover much of the model, but not every remaining conflict. |

## Findings

Verified:
- The canonical durable artifact structure already exists under `docs/execution/` and `docs/adr/`.
- The strongest remaining conflicts are live contract mismatches, not missing directories: stale top-level execution docs, a root `CURRENT_WORK.md` file that still behaves like an active board, and setup or validation surfaces that do not fully reinforce the tracked-packet model.
- `.botbrigade/` is already described as scratch-only in the main repo guidance, so the remaining work is to remove any operational signals that accidentally make it feel canonical.

Inferred:
- Phase 1 should harden the current tracked model rather than introduce another structural change.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: success criteria, affected surfaces, validation strategy, and rollout story
- Validation or proof impact: add or update integrity checks for shim behavior, task-packet validation, and stronger template or guard expectations

## ADR Impact

- ADR required or updated: yes
- Path: `docs/adr/ADR-0001-canonical-execution-artifacts.md`
- Decision changed: Phase 1 now needs to be described as the implemented canonical tracked-artifact model, with explicit root shim behavior and scratch-only `.botbrigade/` expectations

## Open Questions

Pending:
- Whether the top-level `docs/execution/*.md` packet should remain a long-term second mode or later collapse into an index is still a deferred product choice, not part of this slice
