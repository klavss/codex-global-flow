# ADR-0002: Explicit Clean-Slate Challenge Gate For T2

## Status

Accepted

## Decision Type

workflow-contract

## Owners

- Rollout owner: repo maintainer
- Rollback owner: repo maintainer

## Date

2026-04-07

## Context

Workflow V1 kept clean-slate review as an important idea, but the repo-first reset made the gate softer in practice.

The new lean workflow still named `clean_slate_reviewer`, but a `T2` task could look ready without making the clean-slate outcome explicit in the plan. That created a weak point:

- same-thread self-critique could look "close enough"
- future `T2` work could skip the challenge outcome without leaving a visible gap
- the packet did not force reviewers to say whether clean-slate review passed or was explicitly waived

The goal is to strengthen the gate without rebuilding old workflow sprawl.

## Decision

For `T2` work:

- the plan must record explicit clean-slate challenge fields
- the clean-slate outcome must be either `passed` or `waived` before broad implementation starts
- a same-thread fallback must be recorded as a waiver, not treated as equivalent to clean-slate review
- `preflight` must fail when the clean-slate outcome is missing or still pending

For `T1` work:

- the docs and skill guidance should state the same expectation
- enforcement stays documentation-led for now

## Decision Record Discipline

- This ADR records the workflow-contract change that makes clean-slate evidence explicit in the packet and enforceable for `T2`.
- The repo maintainer owns keeping this ADR current.
- The active plan, review report, release-rollout note, and guard tests should link back to this ADR when this rule changes.

## Affected Surfaces

- `AGENTS.md`
- `docs/workflow.md`
- `docs/task-packets.md`
- `.agents/skills/botbrigade/SKILL.md`
- `docs/execution/templates/plan.md`
- `docs/execution/templates/working-memory.md`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_guard.py`

## Tradeoffs

What gets better:

- clean-slate review becomes harder to skip silently on `T2`
- same-thread fallback stays honest instead of pretending to be equivalent
- the packet tells reviewers exactly what happened at the challenge gate

What gets worse:

- `T2` plans gain a few more required fields
- `preflight` gets slightly stricter

What alternatives were rejected:

- adding a new workflow doc just for clean-slate review
- adding a new helper role
- enforcing the rule through hooks instead of the existing explicit script path
- enforcing the rule for all tiers immediately

## Rollout And Rollback

- Rollout owner: repo maintainer
- Rollback owner: repo maintainer
- Rollback action: revert the clean-slate gate change and restore the earlier guard behavior
- Reversibility limits: packets created after rollout may keep the extra fields, but the repo contract itself is easy to revert

## Observability And Stop Conditions

- Watch for unexpected `preflight` failures on honest `T2` packets
- Watch whether users or agents misread the clean-slate fields or duplicate the same information in multiple places
- Stop or roll back if the rule creates noise without improving challenge quality
- Expected failure modes are over-strict matching, vague field names, or waiver language that is still too easy to misuse

## Compatibility And Migration

- `T2` tasks need to record the clean-slate outcome explicitly
- `T1` tasks are encouraged to do the same, but they are not blocked by `preflight`
- No legacy compatibility path is added back

## Revisit Trigger

- Revisit this ADR if `T1` work also proves too easy to ship without meaningful challenge pressure, or if the `T2` check creates friction without improving review quality
