# BotBrigade Gates

Use this file as the source of truth for phase control. A phase is not done because it happened. A phase is done only when its gate passes.

General rules:

- do not advance to the next gate until the current gate passes
- if a gate is waived, `Lead` must record `Waiver ID`, gate, why it happened, and the risk it creates
- if a gate fails, route the work back to the right role instead of muddling forward
- `major` drift reopens planning; boundary or control-surface drift also reopens architecture review

Control summary:

- before broad implementation starts, Gates 0, 1, 2, and Gate 3 when triggered must pass
- before another meaningful slice continues, the latest Gates 4 and 5 must pass
- before merge, ship, or completion, Gate 6 must pass

## Gate 0: Classify

Objective:

- choose the right workflow tier before implementation starts

Required artifact:

- `docs/execution/working-memory.md` or `docs/execution/tasks/<task-id>/working-memory.md` for `T1` and `T2`
- selected tier: `T0`, `T1`, or `T2`
- tier entry rationale based on complexity, ambiguity, blast radius, reversibility, and sensitivity
- owner
- isolation plan
- task ID plus worktree or branch expectation for `T2` when relevant

Pass only if:

- the selected tier matches the real risk
- the owner and write lane are explicit
- the repo surface is concrete enough to start planning
- the lower tier was rejected for a real reason when choosing `T1` or `T2`

Failure action:

- inspect more of the repo
- or move the task to the safer tier before continuing

## Gate 1: Plan Acceptance

Objective:

- produce an accepted plan before coding

Required artifact:

- `docs/execution/plan.md` or `docs/execution/tasks/<task-id>/plan.md` for `T1` and `T2`
- accepted execution brief
- success criteria
- acceptance-to-evidence trace
- architecture-trigger checklist
- constraints and assumptions
- affected surfaces
- milestones and review loops
- validation strategy
- research triggers
- ADR requirement decision
- ADR status and decision owner
- rollback owner, rollback action, reversibility limits, stop condition, observability signals, and expected failure modes for `T2`

Pass only if:

- a fresh agent could resume from the working tree and the plan alone
- the accepted brief and the plan do not conflict
- the success criteria are concrete enough to be proven
- the proof path is chosen before coding
- any required ADR path is identified
- any triggered architecture gate is identified instead of left implicit
- `./scripts/workflow/preflight.sh` passes or the recorded waiver is explicit and reviewable

Failure action:

- send back to `Planner`
- rerun `./scripts/workflow/preflight.sh` after the packet is refreshed

## Gate 2: Challenge

Objective:

- challenge the framing and plan before implementation effort locks in

Required artifact:

- challenge findings recorded in `docs/execution/review-report.md`, `docs/execution/tasks/<task-id>/review-report.md`, or linked from one of them
- `clean_slate_reviewer` output for `T1` and `T2`
- `qa_reviewer` output for `T1` and `T2`
- `docs_researcher` output when facts may have changed or the task touches framework or library selection, major architecture, performance, security, migration, testing-strategy uncertainty, UX or DX or operator surfaces, or another evolving domain
- `research-note.md` when those findings materially change the plan, proof, ADR path, or rollout story
- `Lead` decision: `keep`, `switch`, `hybrid`, or `halt`

Pass only if:

- hidden complexity, rollback gaps, and proof gaps were challenged from a fresh angle
- framework, API, tooling, or best-practice-sensitive claims were checked against current sources when needed
- the accepted minimum validation set is explicit
- open questions are small enough to carry safely
- if research changed scope, proof, ADR path, or rollout, Gate 1 was refreshed before implementation continued

Failure action:

- reopen Gate 1
- or halt until missing research or review happens

## Gate 3: Architecture

Objective:

- make boundary and control-surface decisions explicit before broad implementation

Trigger this gate when the task changes:

- workflow rules
- install, uninstall, or bootstrap behavior
- shared config shape
- helper-agent topology
- workflow gate or contract behavior
- module or service boundaries
- migration, rollback, or compatibility assumptions
- new control surface, flag, mode, or operator step
- architecture-sensitive or high-blast-radius surfaces

Required artifact:

- architecture note or ADR path in `docs/adr/`
- `architecture_reviewer` output when isolated helpers are available
- stable boundaries and invariants
- rejected options worth remembering
- compatibility or migration constraints
- rollback and reversibility story
- observability or stop-condition concerns when `T2` needs them

Pass only if:

- the boundary decision is explicit
- the ADR requirement is satisfied or explicitly waived
- rollback, compatibility, and stop-condition assumptions are recorded before broad implementation starts

Failure action:

- reopen Gate 1 or halt broad implementation

## Gate 4: Execute Slice

Objective:

- implement one meaningful slice of the accepted plan

Required artifact:

- current slice reflected in the active `working-memory.md`
- slice summary
- changed files or diff summary
- drift classification: `none`, `minor`, or `major`
- why the drift class fits
- reopened gate, if any
- self-review note from `Builder` if local concerns were found
- milestone continuation decision

Drift classes:

- `none`: the slice still fits the accepted plan and proof
- `minor`: localized change inside the same tier and boundary; update the packet and local checks before continuing
- `major`: new surface, new boundary, tier increase, invalidated proof, or research that changes the plan

Pass only if:

- the slice materially moves the accepted scope forward
- `major` drift has been rerouted instead of hidden
- the current milestone is still coherent enough to prove
- `./scripts/workflow/audit-workflow.sh` would not flag a stale packet as the only source of truth for the current slice
- the packet says whether the next slice may continue or which gate must reopen first

Failure action:

- send back to `Builder`
- reopen Gate 1 for `major` drift
- reopen Gate 3 when the drift changes boundaries, migrations, install behavior, or control surfaces

## Gate 5: Prove And Review

Objective:

- prove the slice and review it before more work piles on top

Required artifact:

- the active `test-report.md`
- the active `review-report.md`
- commands run
- behavior matrix
- acceptance-to-evidence trace update
- acceptance-trace review
- review findings with routing
- clean-slate review status
- `single-thread fallback` note and waiver when isolation was unavailable

Pass only if:

- the changed behavior is meaningfully exercised
- the current slice has no unresolved blocker findings
- clean-slate review happened when the environment allowed it
- fallback confidence is recorded honestly when isolation was unavailable
- every accepted criterion has a named evidence path or an explicit waiver
- the next slice would not be building on sand
- `./scripts/workflow/commit-check.sh` passes before commit for non-trivial staged work

Failure action:

- send fixes back to `Builder` or `Validator`
- reopen Gate 1 or Gate 3 if review proves the plan or architecture is wrong

Loop rule:

- repeat Gates 4 and 5 for each meaningful slice

## Gate 6: Merge And Completion

Objective:

- decide whether the task is truly ready to merge, ship, or close

Required artifact:

- final acceptance-to-evidence trace
- `Finaliser` disposition: `ship`, `ship-with-known-risk`, or `hold`
- unresolved waivers and residual risks
- workflow-retro signals for escaped defects, repeated findings, or recurring waivers when relevant
- workflow steward follow-up decision when those retro signals cross the reuse threshold
- ADR state for required decisions
- docs, changelog, rollout-note, and backlog decisions
- rollback owner and stop condition for `T2`
- observability signals checked for `T2`

Pass only if:

- every accepted criterion is matched to evidence or an explicit waiver
- required ADRs, rollout notes, and deferred-item moves are complete
- blockers are resolved or clearly held open with a `hold` disposition
- the owner can explain what is verified, what is inferred, and what remains risky
- `./scripts/workflow/ship-check.sh` passes before push, merge, or PR creation

Failure action:

- route the task back to the gate that can actually fix the gap
- do not close on optimism alone
