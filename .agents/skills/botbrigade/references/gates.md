# BotBrigade Gates

Use this file as the source of truth for phase control. A phase is not done because it happened. A phase is done only when its gate passes.

General rule:

- do not advance to the next gate until the current gate passes
- if a gate is waived, `Lead` must record the waiver and reason
- if a gate fails, route the work back to the correct role instead of muddling forward

## Gate 0: Ready

Objective:

- prove the task is grounded in a working-enough repo state

Required artifact:

- known repo state
- bootstrap or install command
- baseline validation command
- one happy path or health path
- missing credentials, sandboxes, or services
- likely changed surface

Pass only if:

- the repo state is explicit enough to work responsibly
- there is a credible way to run or describe the local setup
- missing environment pieces are named instead of hidden
- the likely changed surface is specific enough to inspect

Failure action:

- fix the environment first
- or record a narrow blocker and stop pretending the task is ready

## Gate 1: Intake

Objective:

- understand and sharpen the task well enough to start responsibly

Required artifact:

- raw request
- execution brief
- why refinement was needed when the execution brief materially differs from the raw request
- success criteria
- initial constraints
- chosen mode
- relevant repo areas to inspect

Pass only if:

- the raw request and execution brief do not conflict
- the requested outcome is clear enough to plan
- any major ambiguity or solution bias has been made explicit enough to carry safely
- the changed surface is identified well enough to inspect
- the mode choice is recorded

Failure action:

- read more of the repo
- clarify with the user only if a risky ambiguity remains

## Gate 2: Plan

Objective:

- produce an executable plan before coding

Required artifact:

- plan from `Planner`
- concrete visible todo list

Plan must include:

- problem being solved
- accepted execution brief
- constraints and assumptions
- acceptance criteria
- non-goals
- known risks
- interface or surface map when relevant
- implementation steps
- audit points
- expected tests
- docs, changelog, migration, or release-notes impact

Pass only if:

- the plan is specific enough that `Builder` can implement without guessing architecture
- the plan is clearly derived from the accepted execution brief rather than smuggling in unreviewed design choices
- the visible task list reflects actual implementation work rather than role names
- later roles know which external docs or framework areas may need verification

Failure action:

- send back to `Planner`

## Gate 3: Plan Review

Objective:

- challenge the framing and the plan before implementation

Required artifact:

- findings from `Plan Reviewer`
- alternative plan only if justified
- recommendation: `keep`, `switch`, or `hybrid`
- framing note: keep the brief, refine the brief, or reframe the task
- review lenses that materially affected the recommendation
- source notes when external docs or current best-practice research was needed

Pass only if:

- the execution brief has been attacked from a fresh enough angle
- the plan has been attacked from a fresh enough angle
- framework or best-practice-sensitive claims were checked against current primary sources when needed
- the plan review considered the material review lenses that fit the task rather than only surface-level simplification

Failure action:

- send back to `Plan Reviewer`
- or reopen intake or the plan with `Lead` and `Planner`

## Gate 4: Decision

Objective:

- lock the execution path before coding

Required artifact:

- `Lead` decision record: `keep`, `switch`, `hybrid`, or `halt`
- short rationale

Pass only if:

- there is one accepted plan
- major open design questions are closed or explicitly deferred

Lead may choose:

- `halt`

If `halt` is chosen:

- do not proceed to implementation
- record why continuing would harm the project outcome
- record whether the task should be reframed, restarted from an earlier gate, or stopped entirely

Failure action:

- return to `Planner` or `Plan Reviewer`

## Gate 5: Build Slice

Objective:

- implement one meaningful slice of the accepted plan

Required artifact:

- slice summary
- changed files or diff summary
- note of any deviations from the accepted plan
- self-review note from `Builder` if any local concerns were found

Pass only if:

- the slice is coherent and materially moves the implementation forward
- any major deviation has been explicitly approved by `Lead`

Failure action:

- send back to `Builder`
- or reopen `Decision` if the plan itself no longer fits reality

## Gate 6: Test Evidence

Objective:

- prove the slice, not just hope for it

Required artifact:

- chosen test level and rationale
- tests written or updated by `Validator`, or explicit "no test change needed" rationale
- commands run
- results observed
- covered behavior matrix
- meaningful break attempts
- known gaps, if any

Pass only if:

- the changed behavior is meaningfully exercised
- gaps are explicit rather than hidden
- the chosen test level is justified for the risk and surface area
- happy path plus meaningful edge, failure, and regression behavior were considered

Failure action:

- send back to `Validator`
- or send back to `Builder` if the code is not testable in its current shape

## Gate 7: Review

Objective:

- review quality before more work piles on top

Required artifact:

- findings from `Reviewer`
- severity for each issue
- route for each fix: `Builder`, `Validator`, or `Documenter`
- review lenses checked
- incompleteness or future-risk notes

Severity:

- `blocker`: must fix before moving on
- `major`: should fix before the next major slice unless explicitly deferred
- `minor`: fix when practical
- `note`: informational

Pass only if:

- there are no unresolved `blocker` findings
- the current slice is acceptable enough to build on
- test evidence is strong enough that the next slice is not building on sand

Failure action:

- route fixes back to `Builder` or `Validator`

Loop rule:

- repeat Gates 5-7 for each meaningful slice

## Gate 8: Release Hygiene

Objective:

- align maintenance artifacts with reality

Required artifact:

- `Documenter` report
- trigger matrix outcome
- docs, changelog, release notes, examples, migration notes, or commit-story changes, or explicit "none required"

Pass only if:

- required artifacts are updated
- public or maintainer-facing changes are documented honestly
- the Documenter checked each trigger explicitly rather than skipping by omission

Failure action:

- send back to `Documenter`

## Gate 9: Final

Objective:

- make the last holistic ship decision

Required artifact:

- `Finaliser` verdict: `ship`, `ship-with-known-risk`, or `continue`
- blockers
- non-blocking concerns
- residual risks
- unresolved waivers, if any
- confidence note
- `Lead` closing statement

Pass only if:

- `Finaliser` has reviewed the finished change
- `Lead` has recorded the outcome and remaining risk
- blocker findings are resolved or consciously waived

Failure action:

- route fixes back to `Builder`, `Validator`, or `Documenter`
- rerun the necessary lower gates before returning here
