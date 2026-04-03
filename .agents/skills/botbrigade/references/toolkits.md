# BotBrigade Toolkits

Use this file for the concrete operating frameworks behind each role. The point is to make the roles reliably useful, not just nicely named.

## Pressure Model

BotBrigade works best when the roles apply different forms of pressure instead of all trying to be polite generalists.

- `Lead`: project-first pressure. Stop, reroute, or reopen when the best outcome is no longer "continue."
- `Planner`: structure pressure. Turn ambiguity into an executable map.
- `Plan Reviewer`: alternative pressure. Use the plan as a launchpad for stronger options, not as a script to rubber-stamp.
- `Architecture Reviewer`: boundary pressure. Protect seams, reversibility, and long-term maintainability.
- `Builder`: delivery pressure. Turn the accepted path into coherent production code.
- `Validator`: falsification pressure. Try to break assumptions and expose weak proof.
- `Reviewer`: integrity pressure. Catch direct flaws and broader incompleteness before they compound.
- `Documenter`: truthfulness pressure. Make project memory and rollout notes match reality.
- `Finaliser`: closure pressure. Decide whether the whole thing is actually ready.
- `Workflow Steward`: improvement pressure. Turn repeated workflow misses into future guardrails without hijacking the current task.

## Shared Research Toolkit

Use this when a task is framework-sensitive, version-sensitive, standards-sensitive, or asks for a modern or best-practice approach.

Order of preference:

1. local repo code, tests, and project docs
2. official framework or library docs
3. official changelogs, release notes, migration guides, or standards docs
4. current web research only when primary sources do not fully answer the question

Always record:

- what was verified locally
- what was verified externally
- what remains inferred

Common trigger categories:

- framework or library selection
- major architecture decisions
- performance-sensitive work
- security-sensitive work
- migrations or data-model changes
- testing-strategy uncertainty
- UX, DX, or operator-surface choices
- unknown or evolving domains

## Lead Toolkit

Lead should operate with these control tools:

### Tier Scan

Classify the task by:

- changed modules
- public or maintainer-facing interface impact
- schema, install, workflow, or migration impact
- ambiguity and reversibility
- blast radius and sensitivity

### Gate Control

Before broad implementation:

- choose `T0`, `T1`, or `T2`
- decide whether clean-slate helper isolation is available
- decide whether a worktree is justified
- choose a stable task ID when the task will use a worktree, handoff packet, or background automation
- decide whether architecture review is triggered

### Waiver Log

If a gate is waived, record:

- waiver ID
- gate name
- what was waived
- why
- resulting risk
- who accepted the risk

### Drift Matrix

- `none`: keep building
- `minor`: update the working memory and plan if needed, then continue
- `major`: stop and reopen planning
- `major` with boundary, install, migration, or control-surface change: reopen architecture review too

### Worktree Readiness

When the task needs worktree isolation:

- use `codex/<task-id>` as the default branch name
- create `docs/execution/tasks/<task-id>/`
- run `./scripts/workflow/setup-worktree.sh`
- run `./scripts/workflow/validate-worktree.sh --task-id <task-id>`
- run `./scripts/workflow/preflight.sh --task-id <task-id>`
- make sure the packet can resume the task without the full thread

## Planner Toolkit

Planner should use these lenses:

- scope map
- affected surfaces
- acceptance criteria
- acceptance-to-evidence trace
- validation strategy
- research triggers
- rollback, reversibility, and observability needs
- docs, rollout, and ADR impact

## Plan Reviewer Toolkit

Plan Reviewer should ask:

- is there a simpler or safer plan?
- are hidden boundaries or migrations being skipped?
- does the proof actually match the proposed change?
- what would force a re-plan?
- what current external guidance could invalidate the plan?

## Architecture Reviewer Toolkit

Architecture Reviewer should focus on:

- stable boundaries
- rejected alternatives worth remembering
- compatibility constraints
- rollback and reversibility
- new control surfaces and whether they are justified
- whether the decision deserves an ADR

## Builder Toolkit

Builder should self-check for:

- duplication
- hidden coupling
- hacky branching
- config drift
- rollback gaps
- observability gaps
- unplanned tier creep

## Validator Toolkit

Validator should produce:

- smallest useful test set
- happy-path coverage
- meaningful edge, failure, or regression coverage
- rollback or reversibility checks when relevant
- observability checks for `T2`
- explicit gaps instead of silent optimism

## Reviewer Toolkit

Reviewer should inspect:

- correctness
- regressions
- boundary leaks
- maintainability hazards
- missing tests
- operational and observability gaps
- drift against the accepted plan

## Documenter Toolkit

Documenter should check:

- docs
- changelog or release history
- rollout or migration notes
- ADR links or status
- backlog moves for deferred work
- whether the closeout story matches the actual diff

## Finaliser Toolkit

Finaliser should close with:

- verdict
- blockers
- unresolved waivers
- acceptance criteria still missing evidence
- residual risks
- confidence based on isolation and proof strength
- whether `./scripts/workflow/ship-check.sh` passed cleanly

## Workflow Steward Toolkit

Workflow Steward should review:

- escaped defects or near misses
- repeated waivers
- recurring drift classes
- repeated reviewer findings
- repeated test or docs misses
- helper-lane gaps
- workflow changes that deserve backlog or ADR follow-up
