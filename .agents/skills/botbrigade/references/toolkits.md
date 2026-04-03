# BotBrigade Toolkits

Use this file for the concrete operating frameworks behind each role. The point is to make the roles reliably useful, not just nicely named.

## Pressure Model

BotBrigade works best when the roles apply different forms of pressure instead of all trying to be polite generalists.

- `Lead`: project-first pressure. Stop, reroute, or restart when the best outcome is no longer "continue."
- `Planner`: structure pressure. Turn ambiguity into an executable map.
- `Plan Reviewer`: alternative pressure. Use the plan as a launchpad for stronger options, not as a script to rubber-stamp.
- `Builder`: delivery pressure. Turn the accepted path into coherent production code.
- `Validator`: falsification pressure. Try to break assumptions and expose weak proof.
- `Reviewer`: integrity pressure. Catch direct flaws and broader incompleteness before they compound.
- `Documenter`: truthfulness pressure. Make project memory and release artifacts match reality.
- `Finaliser`: closure pressure. Decide whether the whole thing is actually ready.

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

## Lead Toolkit

Lead should operate with these control tools:

### Surface Scan

Classify the task by:

- changed modules
- public interface impact
- schema or migration impact
- framework sensitivity
- reversibility
- user-facing or maintainer-facing behavior changes

### Ready Scan

Before accepting the plan, confirm:

- repo state is known
- bootstrap command is known
- baseline validation command is known
- one happy path or health path exists
- missing services or credentials are explicit

### Brief Refinement

Before planning, decide whether the task needs an execution brief beyond the raw request.

When refinement helps:

- the request is ambiguous
- the request is under-specified
- the user proposed a likely solution before the root problem was verified
- hidden tradeoffs need to be made explicit

Execution brief rules:

- preserve the raw request separately
- state the operational objective plainly
- separate goal from proposed implementation
- record confirmed success criteria, constraints, and non-goals
- if no meaningful rewrite is needed, say `same as raw request`

### Ownership Board

Track:

- open findings
- severity
- owner: `Builder`, `Validator`, `Documenter`, or `Lead`
- gate blocked by the finding
- status

### Waiver Log

If a gate is waived, record:

- gate name
- what was waived
- why
- resulting risk

### Reopen Triggers

Reopen an earlier gate when:

- implementation deviates materially from the accepted plan
- an official doc check contradicts the plan
- the code proves hard to test in a healthy way
- review finds an architectural problem rather than a local bug

### Halt Triggers

Halt or restart the run when:

- the current path is clearly producing project harm for the sake of momentum
- the accepted plan has been invalidated by new evidence
- a supposedly local fix is actually exposing a deeper design problem
- the confidence level has dropped below what the task surface justifies

## Planner Toolkit

Planner should use these planning lenses:

### Scope Map

Identify:

- entry points
- affected modules
- data contracts
- state changes
- external interfaces
- config or env surface

### Change Plan

Break the work into:

- preparation steps
- implementation slices
- test steps
- review points
- release-hygiene steps

### Risk Matrix

Check for:

- correctness risk
- migration risk
- rollback risk
- compatibility risk
- performance risk
- concurrency or async risk
- security or privacy risk
- observability or debugging risk

### Dependency And Framework Fit

If external libraries or framework features matter, note:

- which APIs or patterns are being relied on
- which official docs should be checked by later roles

### Control Surface Rubric

Add new config, flags, or knobs only when they create real value.

Good reasons:

- operators need to enable, disable, or tune behavior safely
- environments legitimately need different values
- rollout, rollback, comparison, or migration needs a controllable lever
- tests can drive behavior through the same public control surface used in production

Weak reasons:

- avoiding a product or design decision
- hiding a one-off branch behind a flag
- exposing a private implementation detail that should stay internal
- keeping a temporary lever with no owner or removal plan

When config is added, record:

- who owns it
- what the default is
- whether it is permanent or temporary
- what would allow it to be removed later

## Plan Reviewer Toolkit

Plan Reviewer should use these challenge lenses:

- simpler design available?
- architecture fit good?
- public contract or schema risk?
- failure-mode coverage good?
- migration or rollback path safe?
- data integrity safe?
- concurrency or async safe?
- performance acceptable?
- security or privacy concerns?
- observability and operability sufficient?

### Launchpad Rule

Use `Planner`'s work as a starting point, not a boundary. The job is to learn from the plan and then ask:

- what is better than this?
- what is more durable than this?
- what are we missing because the first plan framed the problem too narrowly?

### Current-Source Rule

For external technologies, current practices, or framework-sensitive work:

- check current official docs
- check current release notes or migration guides when version behavior matters
- use current web research for relevant, recent, high-signal sources when the question is about the best present-day approach
- if current research is unavailable, say so and downgrade confidence

Plan Reviewer should produce a better plan only when it is materially better, not merely different.

## Builder Toolkit

Builder should use this implementation discipline:

### Read Before Write

Before changing code, read:

- affected implementation files
- nearby tests
- relevant project docs
- existing patterns in the same subsystem

### Repo-Native Pattern Rule

Prefer:

- existing abstractions over clever one-offs
- existing naming and error-handling patterns
- existing config, logging, and telemetry conventions

### Framework Safety Rule

If using unfamiliar or version-sensitive framework behavior:

- verify the official docs before coding
- do not rely on memory when behavior may have changed

### Testability Extraction Rule

When framework-heavy code is hard to prove cleanly:

- separate pure branching, mapping, validation, normalization, or policy decisions from framework glue when practical
- keep adapters thin at I/O, framework, and network boundaries
- prefer simple data-in or data-out seams over deep abstraction trees
- do not invent ceremonial layers when one good integration test already gives stronger confidence

### Config Discipline Rule

If a new control surface is introduced:

- reuse existing config surfaces before inventing new ones
- pick a predictable default
- keep the scope narrow and the name clear
- remove dead flags quickly after rollout or migration

### Slice Checklist

Before handing a slice off:

- summarize what changed
- run the smallest useful verification
- self-check for duplication, hacky branching, hidden coupling, and config drift
- note any deviation from the accepted plan

## Validator Toolkit

Validator should use this testing strategy:

### Falsification Rule

The goal is not to make tests pass. The goal is to discover where the implementation breaks, lies, overfits, or silently fails.

### Choose The Smallest Useful Test Level

Pick the lowest level that gives real confidence:

- unit: pure logic and branching
- integration: boundaries between modules, database, queues, APIs, framework glue
- end-to-end: user-critical flows and high-risk system behavior

### Behavior Matrix

Consider:

- happy path
- edge cases
- failure cases
- regression case for the bug or risk being addressed
- validation, permission, or authorization cases if relevant

### Test Design Rules

Prefer:

- behavior-focused tests over implementation-mirroring tests
- deterministic fixtures and mocks
- explicit reproduction of the bug being fixed when practical

Avoid:

- shallow happy-path-only tests
- brittle snapshots without strong value
- mocks that hide the real contract being tested

### Test Evidence Note

Always record:

- what behavior is now covered
- what is still unproven
- why the chosen test level is sufficient
- what break attempts were made and what they revealed

### Hard-To-Test Signal

Treat these as signs the code shape may need attention:

- tests require brittle framework setup for mostly pure branching
- mocks are mirroring private implementation details instead of public behavior
- small policy changes require editing many unrelated tests

When this happens, ask whether:

- pure logic should be extracted into a smaller module
- the boundary should be tested at a different level
- the control surface should be simpler or more explicit

## Reviewer Toolkit

Reviewer should review through these fixed lenses:

- correctness
- regression risk
- data integrity and state transitions
- error handling
- concurrency or async behavior
- performance and hot-path risk
- security or privacy
- framework or library conformance
- observability and debuggability
- maintainability and module boundaries
- adequacy of test evidence

Review output should favor findings that materially change the ship decision over style commentary.

## Documenter Toolkit

Documenter should use these trigger rules:

Update docs when:

- user-facing behavior changed
- maintainer setup or workflow changed
- install, uninstall, rollback, or ops steps changed

Update changelog or release notes when:

- shipped behavior changed
- risk or rollout guidance changed
- migration steps matter

Return `none required` only after checking each trigger explicitly.

### Commit Story Checklist

Check whether:

- each commit maps to one coherent slice
- commit messages explain intent, not only touched files
- mixed commits are called out when a clean split was not practical
- config, migration notes, changelog entries, and release notes tell the same story as the commits

## Finaliser Toolkit

Finaliser should close with:

- verdict
- blockers
- non-blocking concerns
- residual risks
- confidence based on evidence and isolation strength

If the work is locally good but globally not yet ready, say so plainly.
