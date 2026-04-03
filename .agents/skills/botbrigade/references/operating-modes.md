# BotBrigade Task Tiers

Task tiers help `Lead` scale the same protocol to different task surfaces. Tiers do not lower rigor. They decide how much planning, helper review, rollback thinking, and documentation the task needs.

Classify with the same lenses every time:

- complexity
- risk
- ambiguity
- blast radius
- reversibility
- sensitivity

## T0

Use when the work is:

- small
- reversible
- low ambiguity
- low blast radius
- not changing shared workflow, install, migration, schema, or architecture surfaces

Keep:

- one owner
- a short plan note or explicit intent
- one proof step
- closeout doc check

By default:

- tracked execution docs are optional
- helper agents are optional
- same-thread review can be enough unless risk grows

## T1

Use for the default non-trivial slice:

- multi-file work
- behavior changes
- non-trivial refactors
- local tooling changes
- moderate ambiguity or moderate rollback cost

Require:

- tracked `working-memory.md`, `plan.md`, and `test-report.md`
- accepted plan before coding
- challenge helpers
- clean-slate review when isolated helpers are available
- explicit drift handling
- architecture review too when the slice changes boundaries, shared contracts, install behavior, migrations, rollback assumptions, or other control surfaces

## T2

Use when the work changes:

- workflow rules
- install or uninstall behavior
- shared config shape
- helper-agent topology
- architecture or module boundaries
- migrations or rollback-sensitive behavior
- security-sensitive or high-blast-radius surfaces

Require:

- everything from `T1`
- architecture review
- ADR for workflow-contract, dependency, control-surface, migration, helper-topology, or other durable architecture decisions
- rollback, reversibility, and observability notes before broad implementation
- stricter review and merge or completion evidence
- release or rollout notes unless waived explicitly

## Legacy Mapping

These older names still map to the new tiers:

- `Quick` -> `T0`
- `Standard` -> `T1`
- `High-Risk` -> `T2`
