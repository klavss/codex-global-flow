# Workflow V2 Design

## 1. Executive summary

Workflow V2 should stay true to BotBrigade's best ideas:

- one owner in the write lane
- explicit planning before coding
- read-only critique before commitment
- proof before closeout

The main change is where the workflow lives and how it is enforced.

V1 behaves like a global install product. V2 should be repo-first. The repository should carry the workflow contract, helper-agent wiring, local setup, and lightweight enforcement. Global install should become an optional convenience layer, not the main source of truth.

This keeps the workflow easier to trust, easier to review, safer to evolve, and less likely to leak repo-specific rules into unrelated projects.

## 2. Design goals

- Improve planning quality without forcing heavyweight ceremony on small tasks.
- Catch blind spots early with read-only critique and targeted research.
- Make the workflow easier to follow by agents, reviewers, and mixed human-agent teams.
- Reduce drift between docs, skills, install surfaces, and packaged config.
- Make migration and uninstall safer than they are today.
- Prefer repo-scoped governance and optional global acceleration.

## 3. Current-state problems

- The workflow contract is split across too many surfaces: root `AGENTS.md`, packaged `AGENTS.md`, BotBrigade skill prose, packaged config, packaged agent files, install spec, scripts, and README.
- The active-work artifact model is conflicted. `CURRENT_WORK.md` and `BACKLOG.md` are treated as official, but BotBrigade also treats `.botbrigade/` as the main working-memory surface.
- The current installer manages global `~/.codex` surfaces and now has a manifest-aware migration seam for helper-topology changes, but the full install path remains a compatibility bridge rather than the primary recommendation.
- `botbrigade-only` is presented as the core workflow, but the main skill still assumes helper-agent support that only the full install wires up.
- Enforcement is mostly social. The repo has good intent, but not enough contract checks to stop drift.

## 4. Target-state architecture

### 4.1 Repo-first governance

The repo becomes the canonical home for:

- workflow rules
- helper-agent definitions
- local setup and worktree bootstrap
- enforcement scripts
- durable design records
- drift checks

Global install remains supported only as:

- optional personal defaults
- optional bootstrap for users who want a faster first-run setup
- compatibility mode for existing installs

### 4.2 Canonical artifact model

#### Tracked, canonical artifacts

These are the durable surfaces that define the workflow contract:

- `AGENTS.md`
  - short repo policy, task tiering, routing, and closeout rules
- `docs/execution/working-memory.md`
  - active milestone, decisions, drift, blockers, and next steps
- `docs/execution/plan.md`
  - accepted execution brief, implementation plan, and validation strategy
- `docs/execution/test-report.md`
  - commands, behavior matrix, evidence, and known gaps
- `docs/execution/review-report.md`
  - review findings, routing, and residual risk
- `docs/execution/backlog.md`
  - deferred work only
- `docs/execution/release-rollout-note.md`
  - migration, rollout, or maintainer-facing change notes when needed
- `docs/execution/templates/*`
  - reusable tracked-artifact templates
- `docs/execution/tasks/*`
  - task packets for worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work
- `.codex/config.toml`
  - repo-scoped Codex configuration, skill registration, and stage-to-agent routing
- `.codex/agents/*.toml`
  - read-only helper-agent definitions used by this repo
- `.codex/hooks.json`
  - optional lightweight local enforcement
- `scripts/workflow/*`
  - workflow validation, drift checks, and setup helpers
- `docs/workflow-v2-design.md`
  - target-state design and migration contract
- `docs/adr/ADR-*.md`
  - durable architecture and workflow decisions
- `CHANGELOG.md` or another single release-history surface
  - shipped workflow changes and migration notes

#### Ignored, runtime scratch space

Ignored local notes may still exist under `.botbrigade/`, but they are scratch only.

These stay ignored by default. They can help an individual agent think, but they are never the canonical repo record.

#### Deprecated or compatibility artifacts

- `CURRENT_WORK.md`
  - compatibility surface during migration only
- packaged duplicate `AGENTS.md`
  - should become generated from the repo source or be removed from the canonical path
- visible `skills/` mirror
  - keep only if it is actually enforced and kept honest; otherwise remove the promise

### 4.3 Tracked vs ignored memory policy

Use this simple rule:

- If the artifact is needed to understand, reproduce, migrate, review, or audit the repo later, track it.
- If the artifact is only helping the current thread think or stage work, ignore it.

Examples:

- An architecture decision belongs in `docs/adr/`.
- A temporary personal note can live in `.botbrigade/`.
- Deferred future work belongs in `docs/execution/backlog.md`.
- A one-off planning scratchpad does not belong in Git.

### 4.4 Task tiering

Use one classification lens everywhere:

- complexity
- risk
- ambiguity
- blast radius
- reversibility
- sensitivity

#### T0

Use for:

- one small surface
- low ambiguity
- low blast radius
- easy reversibility
- no workflow, install, migration, schema, or architecture change

Required:

- one owner
- short plan note or explicit intent
- one proof step
- closeout doc check

Tracked execution docs and helper lanes are optional unless the task grows.

#### T1

Use for:

- multi-file work
- behavior changes
- non-trivial refactors
- local tooling changes
- moderate ambiguity or rollback cost

Required:

- one owner
- accepted plan before coding
- proof plan before coding
- challenge helpers
- explicit drift classification
- clean-slate review when isolated helpers are available
- architecture review too when the slice changes boundaries, shared contracts, install behavior, migrations, rollback assumptions, or other control surfaces

#### T2

Use for:

- workflow changes
- installer or config changes
- architecture or boundary changes
- schema or migration changes
- security-sensitive work
- high blast radius or rollback-sensitive work

Required:

- everything from `T1`
- architecture review lane
- ADR before broad build work for workflow-contract, dependency, control-surface, migration, helper-topology, or other durable architecture decisions
- rollback, reversibility, and observability notes
- stronger test evidence
- tracked rollout or migration notes
- dedicated branch or worktree when the repo surface is broad enough to justify it

### 4.5 Gate model

Workflow V2 uses seven practical gates. Gate 3 is conditional, but it is still a real gate with a real reopen rule.

Use this simple control summary:

| Stage | What must be true before you continue |
| --- | --- |
| Before broad implementation starts | Gates 0, 1, 2, and Gate 3 when triggered have passed or have an explicit tracked waiver. |
| Before another meaningful slice continues | The latest Gates 4 and 5 have passed with recorded drift class, proof, review, and reopen status. |
| Before merge or completion | Gate 6 has passed with acceptance-to-evidence traceability, ADR state, rollback or observability notes for `T2`, and explicit residual-risk wording. |

#### Gate 0: Classify

Decide the task tier, owner, isolation plan, and whether a worktree is needed.

#### Gate 1: Plan Acceptance

Write the smallest useful accepted plan before coding.

Output:

- accepted execution brief
- success criteria
- acceptance-to-evidence trace
- proof plan
- architecture-trigger checklist
- ADR status and decision owner
- rollback owner, stop condition, observability signals, and expected failure modes for `T2`
- doc, ADR, and rollout impact guess

#### Gate 2: Challenge

Run read-only critique, research, and test-design help as needed.

Output:

- resolved plan feedback
- confirmed research notes for unstable facts
- accepted minimum validation set
- `keep`, `switch`, `hybrid`, or `halt`

#### Gate 3: Architecture

Only for triggered work.

Output:

- architecture note or ADR
- boundary decision
- rollback or migration story
- compatibility constraints
- stable invariants
- rejected options worth remembering

#### Gate 4: Execute Slice

Build one meaningful slice and record drift before moving on.

Output:

- working change
- drift classification: `none`, `minor`, or `major`
- why the drift class fits
- reopened gate when needed
- milestone continuation decision

#### Gate 5: Prove And Review

Validate and review the slice before more work piles on top.

Output:

- updated test report
- updated review report
- acceptance-trace review
- clean-slate review status
- milestone decision
- explicit continue or reopen call

#### Gate 6: Merge And Completion

Do final closeout, merge, or ship decision-making.

Output:

- final acceptance-to-evidence trace
- docs, ADR, backlog, and rollout-note decision
- `ship`, `ship-with-known-risk`, or `hold`
- workflow steward follow-up decision when repeated drift, repeated waivers, or escaped defects appear

### 4.6 Agent role model

Keep the role model small and consistent.

#### Write lane

- `owner`
  - the only writer
  - responsible for plan acceptance, slice control, and closeout honesty

#### Read-only helper lanes

- `planner`
  - optional second planning lane for resumable plan packets
- `clean_slate_reviewer`
  - hidden complexity, scope creep, rollback gaps, and reopen pressure
- `docs_researcher`
  - current external facts and repo impact
- `qa_reviewer`
  - smallest high-value proof set, failure surfaces, and observability gaps
- `architecture_reviewer`
  - boundaries, seams, modularity, migration, maintainability
- `code_reviewer`
  - final correctness, regression, and merge review
- `context_keeper`
  - resumability, handoff packets, and stale-artifact checks

#### Continuous-improvement lane

- `workflow_steward`
  - reviews repeated waivers, drift patterns, and workflow misses after the task
  - proposes backlog or ADR follow-up
  - does not become a second owner in the live task

Decision authority stays simple:

- `Lead` is the in-flight decider
- `Architecture Reviewer` is a read-only triggered critic for boundary and control-surface risk
- `Workflow Steward` is post-task only unless the task itself is workflow maintenance

Not every task needs every helper. The tier and triggers decide that.

### 4.7 Architecture review lane

This is new and should be explicit.

Trigger it when a task changes:

- workflow rules
- repo operating model
- install, uninstall, or bootstrap behavior
- shared config shape
- helper-agent topology
- core module boundaries
- workflow gate or contract behavior
- new control surface, flag, mode, or operator step
- migration, rollback, or compatibility assumptions
- architecture-sensitive or high-blast-radius surfaces

The lane produces a short note, not a big essay:

- what boundary is changing
- what alternatives were rejected
- what must stay stable
- compatibility constraints
- how rollback works
- what signals would tell us to stop or revert

For high-risk or durable workflow decisions, this becomes a tracked ADR.

### 4.8 Research triggers

Research is mandatory when facts may have changed or are easy to misremember.

Trigger research when the work touches:

- framework or library selection
- major architecture decisions
- performance-sensitive work
- security-sensitive work
- migrations or data-model changes
- testing-strategy uncertainty
- UX, DX, or operator-surface choices
- unknown or evolving domains
- Codex capabilities, local environments, hooks, or automations
- install, package, or external API behavior

Use primary sources first. If the repo design depends on a changing external behavior, capture the result in the plan or ADR.

If research changes scope, proof, ADR path, rollout story, or a key assumption:

- stop the current slice
- refresh the plan
- refresh or create `research-note.md`
- reopen architecture review too when the finding changes boundaries, control surfaces, migration rules, or rollback assumptions

### 4.9 Drift detection and re-plan rules

V2 should treat drift as a normal event, not as a failure.

Classify drift as:

- `none`
  - the slice still fits the accepted plan and proof
- `minor`
  - the slice grew locally but stayed inside the same tier and boundary
- `major`
  - the change touched a new top-level surface, raised the tier, invalidated the proof, changed the boundary, or changed a key external assumption

Use this continuation table:

| Drift class | What it means | Continue only if |
| --- | --- | --- |
| `none` | The slice still fits the accepted plan, boundary, and proof. | The packet, proof, and review artifacts are current. |
| `minor` | The slice grew locally but stayed inside the same tier and boundary. | The packet and plan are updated locally, the drift rationale is recorded, and the slice is rechecked before more work piles on. |
| `major` | The real task changed enough that the accepted plan or boundary is no longer trustworthy. | Never continue directly. Reopen the right gate first. |

Re-plan when any of these happen:

- a new top-level surface is touched
- the work jumps to a higher tier
- the accepted proof no longer covers the real change
- a helper review reveals a new risk class
- external research changes a key assumption
- the branch picks up unrelated work

The re-plan rule is simple:

- stop
- update the plan
- rerun only the needed critique lanes
- record the reopen reason in the packet
- reopen architecture review when the drift changes boundaries, install behavior, rollback assumptions, or control surfaces
- continue only with the new accepted scope

### 4.10 ADR discipline

Use ADRs only for durable decisions, but use them strictly once a decision qualifies. ADRs are the canonical record for workflow-contract, dependency, control-surface, migration, helper-topology, and durable architecture choices.

Required ADR cases:

- workflow contract changes
- install and uninstall model changes
- repo-scoped versus global-scope decisions
- agent topology changes
- new enforcement model
- major migration rules
- durable architecture or control-surface decisions discovered during implementation

ADR template should stay short:

- Context
- Decision
- Decision record discipline
- Tradeoffs
- Rollout and rollback
- Observability and stop conditions
- Revisit trigger

### 4.11 Test-report discipline

Every `T1` or `T2` task must decide proof before coding.

Use:

- `docs/execution/test-report.md` for tracked working evidence
- a tracked report in `docs/reports/` only for high-risk, migration, or release-significant changes

Each proof summary should answer:

- what surface changed
- why this test level is enough
- what was run
- what passed
- which happy path was covered
- which edge, failure, or regression case was covered
- what was not run
- what residual risk remains
- which accepted criterion the evidence proves

### 4.12 Backlog discipline

`docs/execution/backlog.md` is for deferred work only.

It should not contain:

- active tasks
- vague wishes
- temporary scratch notes

Each entry should include:

- short title
- why it was deferred
- what event should bring it back

### 4.13 Changelog and commit-story discipline

Use one coherent commit story per slice.

- Keep slice intent in tracked execution docs so another agent can resume cleanly.
- Do not hide unrelated cleanup in feature commits.
- Update `CHANGELOG.md` or the repo’s chosen release-history surface when shipped workflow behavior changes.
- Add migration notes when users must change install, config, or worktree habits.

### 4.14 Worktree protocol

Use worktrees more deliberately.

Required for:

- high-risk tasks
- install and migration work
- automation runs that can write
- long-running handoff work
- parallel non-trivial work that should not share one packet

Rules:

- one writer per branch
- one branch per worktree
- one task packet per active non-trivial task
- do not rely on ignored scratch state surviving handoff
- handoff packet must live in committed docs or be easy to regenerate
- setup scripts should make a fresh worktree runnable quickly

### 4.15 Local environment setup

V2 should define repo-scoped local setup so worktrees are predictable.

Target surfaces:

- `.codex/config.toml`
- repo-local environment setup hooks or actions
- `scripts/workflow/setup-worktree.sh`
- `scripts/workflow/validate.sh`

The first version should focus on:

- dependency bootstrap
- workflow validation
- installer smoke setup

### 4.16 Enforcement hooks and fallback

Hooks should be used carefully because they are currently experimental in Codex docs.

Good hook jobs:

- warn when a high-risk task has no ADR
- warn when workflow docs and package surfaces drift
- warn when install-surface files changed without tests
- warn when a branch is dirty before handoff

Fallback path when hooks are missing or disabled:

- `./scripts/workflow/preflight.sh`
- `./scripts/workflow/audit-workflow.sh`
- `./scripts/workflow/commit-check.sh`
- `./scripts/workflow/ship-check.sh`
- CI contract checks
- reviewer checklist at closeout

Hooks should improve speed, not become a single point of failure.

### 4.17 Automation opportunities

Good automation candidates:

- weekly workflow health audit
- ADR staleness audit
- changelog or release-hygiene audit
- agent-instruction drift audit
- template consistency audit

Automation should be opt-in and mostly read-only at first.

### 4.18 Workflow self-improvement loop

V2 should learn from real misses.

Inputs:

- escaped defects or near misses
- repeated review findings
- frequent waivers
- recurring re-plan causes
- failed migrations
- documentation mismatches

Loop:

- capture the miss in the review or closeout trail
- decide whether it was a one-off stumble or a reusable workflow gap
- update AGENTS, templates, hooks, scripts, or docs only if the fix is reusable
- log durable workflow changes in ADRs or changelog surfaces

## 5. Repo-scoped versus global-install-scoped

### Repo-scoped by default

These should become canonical and live in the repo:

- workflow rules
- tracked execution docs under `docs/execution/`
- `.codex` config
- helper-agent definitions
- local environment setup
- hooks
- validation scripts
- ADRs
- backlog policy
- migration notes

### Global-install-scoped only when optional

These can stay global or optional:

- personal style defaults
- personal communication preferences
- convenience bootstrap install
- optional fallback helper-agent wiring for users who do not trust repo config yet

### Clear decision

Workflow V2 should be repo-scoped first and global-install-scoped second.

## 6. Backward compatibility and intentional breaks

### Preserve

- existing full-install users must remain uninstallable
- existing manifests must remain readable or be migrated
- the core BotBrigade principles stay intact
- current install tests remain part of the safety net

### Change gradually

- full global install becomes compatibility mode, not the primary recommendation
- `botbrigade-only` should be renamed or redefined if it remains helper-light
- duplicate packaged governance files should move toward generated or deprecated status
- stable defaults that Codex now provides globally should stop being managed unless the repo has a clear compatibility reason

### Intentional breaks

- root `CURRENT_WORK.md` stops being the long-term official active-work artifact
- repo-local `.codex/` becomes the preferred contract surface
- tracked `docs/execution/` files replace ignored working-memory files as the shared source of truth
- hooks are advisory and opt-in at first, not treated as universal guarantees

## 7. Migration plan

### Phase 0: Design freeze and source-of-truth decision

Goal:

- agree that V2 is repo-first
- publish the target-state contract before broad changes

Files:

- create `docs/workflow-v2-design.md`
- update `README.md` to point at the design when ready

### Phase 1: Canonical artifact cleanup

Status:

- implemented

Goal:

- remove competing “official” workflow surfaces
- define one tracked memory model and one ignored memory model

Files to modify or create:

- `AGENTS.md`
- `.gitignore`
- create `docs/execution/`
- create `docs/adr/`
- update `.agents/skills/botbrigade/**`
- update `skills/README.md`

Likely deprecations:

- `CURRENT_WORK.md`
  - now a compatibility pointer, not an active board
- the packaged `AGENTS.md` duplicate if it still exists at migration time

### Phase 2: Workflow contract hardening

Goal:

- replace the split workflow contract with one tier, gate, and role model
- harden the execution artifacts so the stricter workflow is auditable
- make pre-build, milestone-continuation, and merge or completion conditions explicit

Files to modify or create:

- update `AGENTS.md`
- update `.agents/skills/botbrigade/**`
- update `docs/execution/**`
- update `docs/adr/**`
- update `README.md`
- update `skills/README.md`
- update `package/codex-home/config.workflow.toml`
- update `package/codex-home/agents/*.toml`
- update `package/install-spec.json`
- update `tests/test_workflow_integrity.py`
- update `tests/test_package_manager.py`

Checks to add:

- tier and gate parity across shipped workflow surfaces
- ADR trigger and artifact presence
- clean-slate review and fallback wording
- drift classification and reopen rules
- acceptance-to-evidence traceability
- architecture-trigger and steward-handoff discipline
- packaged helper-topology consistency

### Phase 3: Repo-scoped Codex integration

Goal:

- make the workflow first-class inside the Codex app for trusted clones

Files to modify or create:

- create `.codex/config.toml`
- create `.codex/agents/*.toml`
- create `docs/codex-app-workflow.md`
- update `AGENTS.md`
- update `.agents/skills/botbrigade/**`
- update `README.md`
- update `skills/README.md`
- update `docs/adr/**`
- update `tests/test_workflow_integrity.py`

Checks to add:

- repo `.codex` config coherence
- agent naming and discoverability
- stage-to-agent mapping consistency
- repo-scoped versus global-bridge documentation honesty

### Phase 4: Worktree and local-environment support

Goal:

- make background work, handoff, and fresh worktrees predictable

Files to modify or create:

- update `.codex/config.toml`
- create `docs/worktree-protocol.md`
- create `docs/execution/tasks/`
- create `scripts/workflow/setup-worktree.sh`
- create `scripts/workflow/init-task-packet.sh`
- create `scripts/workflow/validate-worktree.sh`
- create `scripts/workflow/run-repo-tests.sh`
- update `README.md`
- update `tests/test_workflow_integrity.py`

Checks to add:

- worktree protocol and naming consistency
- task-packet documentation and template presence
- bootstrap and validation script presence
- detached-head branch discipline and handoff-safe ignored-scratch guidance
- app workflow documentation honesty

### Phase 5: Enforcement and drift control

Goal:

- move key workflow rules from prose into cheap checks

Files to modify:

- create `.codex/hooks.json`
- create `docs/workflow-enforcement.md`
- create `scripts/workflow/workflow_guard.py`
- create `scripts/workflow/codex_hook.py`
- create `scripts/workflow/preflight.sh`
- create `scripts/workflow/audit-workflow.sh`
- create `scripts/workflow/commit-check.sh`
- create `scripts/workflow/ship-check.sh`
- update `.codex/config.toml`
- create `tests/test_workflow_enforcement.py`
- update `tests/test_package_manager.py` for new contract coverage

Checks to add:

- docs and package parity
- manifest and install-surface consistency
- visible versus hidden skill-surface honesty
- hook fallback behavior

### Phase 6: Research, automation, and self-improvement

Goal:

- close the loop so the workflow stays current and keeps improving

Files to modify:

- create `docs/workflow-research-and-retro.md`
- create `docs/automation-recipes.md`
- create `docs/workflow-dogfooding.md`
- create `docs/execution/templates/research-note.md`
- update `AGENTS.md`
- update `.agents/skills/botbrigade/**`
- `README.md`
- `docs/codex-app-workflow.md`
- `docs/execution/**`
- `tests/test_workflow_integrity.py`
- `tests/test_workflow_enforcement.py`

Expected outcomes:

- explicit research triggers
- short research notes without plan noise
- recurring-audit prompt pack for Codex app setup
- workflow-retro discipline
- dogfooding plan and simulation results

### Phase 7: Install and compatibility redesign

Goal:

- keep upgrade and uninstall safe while reducing global ownership

Files to modify or create:

- `package/install-spec.json`
- `scripts/package_manager.py`
- `scripts/install.sh`
- `scripts/install-botbrigade.sh`
- `scripts/uninstall.sh`
- `scripts/uninstall-botbrigade.sh`
- `README.md`
- `tests/test_package_manager.py`

## 8. Risk register

### Risk: breaking existing installs

Why it matters:

- uninstall and reinstall safety are part of the repo’s value

Mitigation:

- add manifest-version migration logic before changing install shape
- keep round-trip compatibility tests

### Risk: dual-mode confusion during migration

Why it matters:

- users may not know whether repo-local or global config is in charge

Mitigation:

- document a single preferred path
- label old paths as compatibility mode

### Risk: hooks become brittle or noisy

Why it matters:

- experimental hooks can create frustration and false confidence

Mitigation:

- keep hooks advisory first
- duplicate checks in scripts and CI

### Risk: artifact sprawl returns under a new name

Why it matters:

- V2 could become even more prompt-driven and harder to maintain

Mitigation:

- limit the canonical surfaces
- reject new artifacts unless they remove drift or risk

### Risk: repo-local config depends on trust settings

Why it matters:

- untrusted repos may ignore `.codex` config

Mitigation:

- document trust requirements clearly
- keep optional bootstrap help for users who need it

### Risk: docs and shipped surfaces drift again

Why it matters:

- drift already exists today

Mitigation:

- add contract checks
- prefer generated or single-source files where practical

## 9. Recommended branch and worktree strategy

Use a phased rollout, not a one-shot rewrite.

Recommended structure:

- one planning branch for the design packet if needed
- one implementation branch per migration phase
- one linked worktree per active phase branch
- keep install and migration work isolated from docs-only work

Suggested branch names:

- `codex/workflow-v2-foundation`
- `codex/workflow-v2-enforcement`
- `codex/workflow-v2-install-compat`
- `codex/workflow-v2-worktrees`
- `codex/workflow-v2-automation`

This keeps rollback simpler and makes review easier.

## 10. Recommendation

Choose a phased rollout.

Reason:

- the redesign touches policy, artifacts, helper-agent wiring, install behavior, and compatibility
- the current installer already has meaningful safety logic that should be evolved carefully
- the repo needs a clearer source-of-truth model before it adds more automation or hooks

The first implementation slice should be small:

- make the repo the canonical workflow source
- settle the tracked versus ignored artifact model
- add a migration seam before changing install behavior

## 11. Primary-source design notes

These current Codex/OpenAI docs shaped the V2 direction:

- [AGENTS.md guidance](https://developers.openai.com/codex/guides/agents-md/)
- [Codex config reference](https://developers.openai.com/codex/config-reference/)
- [Advanced config and project trust](https://developers.openai.com/codex/config-advanced)
- [Hooks](https://developers.openai.com/codex/hooks)
- [Automations](https://developers.openai.com/codex/app/automations)
- [Local environments](https://developers.openai.com/codex/app/local-environments)
- [Workflows](https://developers.openai.com/codex/workflows)

The important practical takeaways are:

- repo-scoped `.codex` config is a first-class supported model
- helper lanes should be described as explicit Codex subagent use, not automatic background behavior
- hooks exist but are still experimental, load from repo and home config layers, and multiple matching hooks all run
- current command-hook matcher support is Bash-only
- local-environment setup scripts are a real repo-scoped feature and run automatically for new worktrees
- actions are a real repo-scoped feature, show up in the top bar, and run in the integrated terminal
- fresh worktree threads start detached HEAD by default, so branch discipline needs to explain when to create `codex/<task-id>`
- handoff moves work through Git operations, so ignored files do not travel with the thread
- automations and worktrees are useful, but should not become hard dependencies
- project trust matters for repo-scoped behavior
