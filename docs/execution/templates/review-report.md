# Review Report Template

Use this file after each meaningful review gate or at closeout for non-trivial work.

## Packet Context

- Task ID:
- Execution packet:
- Branch or worktree:

## Scope

Verified:
- Record what was reviewed.

## Isolation And Review Mode

- Review mode: isolated helper / fresh thread / `single-thread fallback`
- Reviewer lane:
- Inputs reviewed:
- Packet-only review possible:
- Fallback waiver ID:
- Confidence statement:

## Review Lenses

- correctness
- regression risk
- maintainability
- workflow integrity

## Findings

| Severity | Area | Evidence | Why it matters | Owner | Status |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Acceptance Trace Review

- Criteria fully evidenced:
- Criteria still missing evidence:
- Evidence trust level for next-slice continuation:

## Milestone Decision

- Safe to build on:
- Drift class seen:
- Reopened gate:
- Continue to next slice:

## Merge Or Completion Gate

- Recommendation: `ship` / `ship-with-known-risk` / `hold`
- Acceptance criteria still missing evidence:
- ADR state checked:
- Waivers checked:

## Residual Risk And Waivers

Pending:
- Record what still carries risk after review.
- List each active waiver by `Waiver ID: WF-*` when relevant.

## Workflow Retro Signals

- Escaped defect or near miss:
- Repeated finding or waiver pattern:
- Steward follow-up required:
- Suggested reusable fix: none / `AGENTS.md` / template / hook or rule / backlog / ADR
