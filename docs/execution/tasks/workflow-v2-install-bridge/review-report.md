# Review Report Template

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
- Confidence effect:

## Review Lenses

- correctness
- regression risk
- maintainability
- workflow integrity

## Findings

| Severity | Area | Evidence | Why it matters | Owner | Status |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Milestone Decision

- Safe to build on:
- Drift class seen:
- Reopened gate:

## Merge Or Completion Gate

- Recommendation: `ship` / `ship-with-known-risk` / `hold`
- Acceptance criteria still missing evidence:
- Waivers checked:

## Residual Risk And Waivers

Pending:
- Record what still carries risk after review.
- List each active waiver by `Waiver ID: WF-*` when relevant.

## Workflow Retro Signals

- Escaped defect or near miss:
- Repeated finding or waiver pattern:
- Suggested reusable fix: none / `AGENTS.md` / template / hook or rule / backlog / ADR
