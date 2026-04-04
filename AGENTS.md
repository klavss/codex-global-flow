Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

Treat work as non-trivial when it spans multiple files or modules, changes architecture or schema, touches framework or tooling-sensitive behavior, or needs careful validation.

For non-trivial software work:

- use `$botbrigade` by default
- keep one owner in the write lane
- use tracked execution docs under `docs/execution/` as the canonical shared task memory
- treat `.botbrigade/` as local scratch only; if a note matters to shared continuity, copy it into `docs/execution/` immediately
- classify the task before coding:
  - `T0`: small, reversible, low-blast-radius work
  - `T1`: the default for multi-file, behavior, or tooling changes
  - `T2`: workflow, install, config, architecture, migration, security, or high-blast-radius work
- keep the workflow lightweight for `T0`, but make `T1` and `T2` stricter on planning, proof, and review

For `T1` and `T2` work:

- refresh the tracked execution packet before implementation:
  - use `docs/execution/tasks/<task-id>/` as the canonical active packet for `T1` and `T2` work
  - treat top-level `docs/execution/*.md` only as a compatibility fallback when no task packet is active
- run `./scripts/workflow/preflight.sh` before broad implementation starts; if hooks are supported, treat them as a fast assist, not as the only control path
- decide how the change will be proven before coding
- before broad implementation starts, make sure the accepted plan, success criteria, evidence path, research triggers, architecture triggers, ADR state, and any required `T2` rollback or observability notes are explicit
- use read-only helper agents at the challenge and review gates
- require clean-slate review when isolated helpers are available; if they are not, record `single-thread fallback`, a waiver, and reduced confidence
- classify drift as `none`, `minor`, or `major`
- before another meaningful slice continues, make sure the packet is current, the drift class is explained, the milestone continuation decision is explicit, and the last proof or review says the work is safe to build on
- reopen the plan when drift is `major`, the proof no longer fits, or the touched surface crosses into new boundaries
- reopen architecture review when the change affects boundaries, shared contracts, install behavior, workflow contracts, new control surfaces, migrations, compatibility assumptions, or rollback assumptions
- before final ship or merge, make sure review evidence, test evidence, ADR state, rollout notes, waivers, and acceptance-to-evidence traceability are current

Additional `T2` rules:

- require an ADR for architecture, dependency, control-surface, migration, workflow-contract, or helper-topology decisions
- require rollback, reversibility, and observability notes before broad implementation starts
- require a named rollback owner, rollback action, reversibility limits, stop condition, observability signals, and expected failure modes before broad implementation starts
- require a review report and release or rollout note unless the owner records a clear waiver
- prefer a dedicated branch or worktree when the repo surface is broad enough to justify it

Worktree and handoff rules:

- use a stable lower-case kebab-case task ID for worktree-backed non-trivial work
- use `codex/<task-id>` as the default branch name
- use `docs/execution/tasks/<task-id>/` as the canonical execution packet for non-trivial work
- run `./scripts/workflow/setup-worktree.sh` before broad implementation in a fresh worktree when possible
- run `./scripts/workflow/validate-worktree.sh --task-id <task-id>` before broad implementation starts
- refresh the packet before handoff; do not rely on `.botbrigade/` surviving handoff
- keep one writer per branch and one active task packet per non-trivial task

Repo-scoped Codex surfaces:

- in trusted clones, prefer `.codex/config.toml` as the primary Codex app surface for this repo
- use `python3 scripts/package_manager.py init|doctor|upgrade` as the repo workflow kit lifecycle
- keep `./scripts/workflow/init-task-packet.sh` as the separate per-task packet-init surface
- keep `python3 scripts/package_manager.py install` and `install --profile botbrigade-only` as the user-global install surfaces
- use `.codex/agents/*.toml` as the canonical custom-agent set for Workflow V2
- use `.codex/hooks.json` as the first-class hook path when the Codex build supports hooks; keep repo scripts as the deterministic fallback
- keep `.agents/skills/*` as the canonical skill surface, including `$botbrigade`
- treat `package/codex-home/*` as the installer-owned portable global base for the full install, not as repo governance or the trusted-clone source of truth

Control-surface ownership:

- `AGENTS.md`
  - repo policy, tier rules, proof expectations, and bridge posture
- `.codex/config.toml`
  - repo-scoped Codex app wiring for trusted clones
- `.codex/agents/*.toml`
  - helper-role definitions, scope limits, and read-only versus write restrictions
- `docs/codex-app-workflow.md`
  - detailed stage mapping, slash-command guidance, mixed human plus agent usage, and migration notes
- `.agents/skills/*`
  - canonical skill source and BotBrigade workflow behavior
- `package/codex-home/*`
  - installer-owned portable global base and full-install compatibility bridge only

Practical rule:

- keep AGENTS at the policy layer
- keep the detailed stage-to-agent mapping in `docs/codex-app-workflow.md`
- do not create a second source of truth by restating the full app-routing story in every surface

For any non-trivial change, even in a single-agent run:

- add or update the smallest useful tests for changed behavior; if no test is added, say why explicitly
- prefer the lowest test level that gives real confidence: unit for pure logic, integration for boundaries, end-to-end for critical flows
- cover the happy path and at least one meaningful edge, failure, or regression case when practical
- keep acceptance criteria traceable to evidence in the plan, test report, and review or closeout notes
- use `./scripts/workflow/commit-check.sh` before commit when the slice is non-trivial and the environment does not run hooks for you
- use `./scripts/workflow/ship-check.sh` before push, merge, or final closeout when the slice is non-trivial and the environment does not run hooks for you
- trigger current-doc research when the work involves framework or library selection, major architecture choices, performance-sensitive work, security-sensitive work, migrations or data-model changes, testing-strategy uncertainty, UX or DX or operator-surface choices, or unknown or evolving domains
- if that research changes scope, proof, risk, ADR path, or rollout, update `plan.md` and `research-note.md`; update or create the ADR too when the decision changes architecture, dependency, control-surface, migration, rollback, or operator guidance
- before closing, check whether docs, examples, `CHANGELOG.md` or another release-history surface, migration notes, or release notes need updates; if none are needed, say that explicitly
- keep the working tree focused; do not mix unrelated edits in the same slice, branch, or commit without saying why
- use multi-agent help for bounded read-only work such as plan critique, docs research, testing strategy, architecture review, or triage when it shortens the critical path
- avoid parallel write work on the same surface unless the ownership split is explicit and the user asked for it
- keep commits focused and readable; each commit should describe one coherent slice and why it exists
- do not hide unrelated cleanup or refactors inside a feature commit unless you say so explicitly
- after closeout, use `workflow steward` when an escaped defect, repeated review finding, repeated waiver, or repeated drift pattern suggests a reusable workflow fix
- `architecture reviewer` is a read-only triggered reviewer, not a second decision-maker in the live write lane

Design for change, control, and testability:

- prefer small modules and clear seams over large intertwined edits
- keep pure decision logic separate from framework glue, I/O, and network calls when practical
- prefer thin adapters around external services and unstable APIs
- prefer configuration-driven behavior when it improves testability, rollback, comparison, or operator control
- reuse existing config surfaces before inventing new flags or knobs
- keep config predictable: centralize switches, thresholds, and modes instead of scattering magic values
- do not add abstraction, flags, or config layers that only serve a one-off case

Planning and tracking documents:

- canonical tracked execution artifacts live under `docs/execution/`
- use `docs/execution/tasks/<task-id>/` as the canonical active packet for `T1` and `T2`
- if the current branch is `codex/<task-id>`, that task packet is the active packet even before it is bootstrapped
- use top-level `docs/execution/*.md` only as a compatibility fallback on non-task branches when no task packet is active
- `docs/execution/plan.md` must be rich enough that a fresh agent can resume from only the working tree and the plan
- `docs/execution/working-memory.md` must preserve the current milestone, decisions, drift, blockers, waivers, and next steps
- `docs/execution/research-note.md` is optional, but use it when current-source findings change the accepted plan, proof, ADR path, or rollout story
- the task-packet `working-memory.md` and `plan.md` are the minimum handoff-safe pair for worktree-backed non-trivial work
- update `docs/execution/test-report.md` whenever validation runs; capture commands, behavior matrix, acceptance-to-evidence traceability, evidence, and gaps
- update `docs/execution/review-report.md` after each meaningful review gate or at closeout for non-trivial review work; use it to capture workflow-retro signals when a reusable miss shows up
- record workflow waivers in `working-memory.md` with `Waiver ID`, `Gate`, `Why`, and `Risk accepted` so hooks and fallback checks can point at the same tracked waiver
- use `docs/execution/backlog.md` only for intentionally deferred items; do not track active work there
- create or update `docs/execution/release-rollout-note.md` when workflow, install, migration, rollout, or maintainer-facing behavior changes
- `workflow steward` is a continuous-improvement role, not a second owner; use it to review repeated waivers, drift patterns, and workflow gaps after the task
- `CURRENT_WORK.md` and root `BACKLOG.md` are migration shims now, not the canonical workflow record; do not put active task state there
- use `docs/worktree-protocol.md` when you need the detailed Local versus Worktree versus Automation-on-Worktree rules
- use `docs/workflow-enforcement.md` when you need the exact rule IDs, hook behavior, fallback commands, and waiver expectations
- use `docs/workflow-research-and-retro.md` for the research-trigger catalog and workflow-retro loop
- use `docs/automation-recipes.md` for recurring Codex app audit prompts after the workflow is stable manually
- use `docs/codex-app-workflow.md` when you need the detailed stage mapping, helper-role boundaries, or migration notes for the repo-scoped Codex path

Use the companion skills when the user explicitly wants one stage only:

- `$botbrigade-plan`
- `$botbrigade-review`
