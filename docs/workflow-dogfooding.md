# Workflow V2 Dogfooding

Workflow V2 should be tested on real task shapes, not only explained.

## Dogfooding Plan

Test the workflow on at least these three shapes:

| Scenario | Tier | What we want to learn |
| --- | --- | --- |
| trivial task | `T0` | the workflow stays light and does not force packet overhead |
| normal multi-file task | `T1` | plan, proof, and review gates stay practical |
| high-risk architecture-sensitive task | `T2` | ADR, rollback, release hygiene, and review gates hold their line |

## Executed Simulation Results

Executed on `2026-04-03` through the workflow guard and integrity suite.

| Scenario | Evidence | Result |
| --- | --- | --- |
| `T0` trivial task | `WorkflowEnforcementTests.test_preflight_is_light_for_t0_without_packet` | `passed` |
| `T1` normal multi-file task | `WorkflowEnforcementTests.test_preflight_requires_task_packet_on_codex_branch`, `test_preflight_uses_top_level_packet_as_compatibility_fallback_off_task_branch`, and `test_commit_warns_for_t1_behavior_change_without_test_report` | `passed` |
| `T2` architecture-sensitive task | `WorkflowEnforcementTests.test_commit_blocks_for_t2_control_surface_change_without_adr`, `test_ship_blocks_when_t2_closeout_artifacts_are_missing`, and `test_ship_passes_for_complete_t2_packet` | `passed` |

## What The Simulations Confirmed

- `T0` can stay lightweight without a forced tracked packet.
- `T1` still expects a resumable packet and evidence before closeout, with task packets as the canonical path.
- `T2` still blocks when ADR, review, test, or release hygiene is missing.
- A complete `T2` packet can pass the final ship gate cleanly.

## Manual Audit Result

Executed on `2026-04-04` by running the `Weekly workflow health audit` recipe manually as a read-only repo review.

Findings fixed in this slice:

- `docs/automation-recipes.md` now includes a manual setup checklist, suggested automation names, and expected findings-only output.
- `docs/workflow-research-and-retro.md` and the research-note template now say more plainly that the note is optional and should stay short.
- Ship-ready `review-report.md` artifacts now require `Steward follow-up required`, so retro capture cannot stay implied.
- This dogfooding document now includes rerun commands, and the integrity suite checks that its named evidence still points at live tests.

## How To Re-Run The Simulation

Use the named tests as the living proof for this document:

```bash
python3 -m unittest tests.test_workflow_enforcement -v
python3 -m unittest tests.test_workflow_integrity -v
```

If a referenced test is renamed or removed, update this document in the same slice so the dogfooding evidence stays honest.

## Next Real-World Dogfood Steps

1. Run one real `T1` multi-file feature slice in a fresh worktree packet.
2. Run the future install-bridge redesign as a real `T2` worktree slice with ADR, rollback notes, and recurring audit follow-up.
3. After two or three real slices, decide which recurring audits should stay optional and which should become strongly recommended.
