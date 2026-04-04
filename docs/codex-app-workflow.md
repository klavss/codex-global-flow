# Codex App Workflow

This repo now treats the trusted-repo Codex path as the preferred way to run Workflow V2.

## Canonical Surfaces

- `AGENTS.md`
  - short repo policy and gate rules
- `.codex/config.toml`
  - repo-scoped Codex app wiring
- `.codex/agents/*.toml`
  - stage-specific custom agents
- `.codex/hooks.json`
  - first-class hook path when the Codex build supports hooks
- `.agents/skills/*`
  - BotBrigade skill entry points
- `docs/execution/*`
  - tracked shared task memory
- `docs/adr/*`
  - durable decisions
- `docs/worktree-protocol.md`
  - Local versus Worktree versus Automation-on-Worktree operations
- `docs/workflow-enforcement.md`
  - rule IDs, hook behavior, fallback checks, and waiver format
- `docs/workflow-research-and-retro.md`
  - research triggers, research-note rules, and workflow-retro discipline
- `docs/automation-recipes.md`
  - manual Codex app setup guidance and recurring audit prompts
- `scripts/workflow/*`
  - bootstrap, packet creation, validation, enforcement, and repo-test helpers
- `package/install-spec.json`
  - installer manifest for the full global compatibility bridge
- `package/codex-home/AGENTS.md`
  - installer-owned portable global `AGENTS.md` content
- `package/codex-home/agents/*.toml`
  - installer-owned portable helper files for the full install
- `package/codex-home/config.workflow.toml`
  - installer-owned bridge fragment for the portable global base
- `package/codex-home/README.md`
  - bridge scope and migration note

`package/codex-home/*` now owns the portable global base for the full install profile. It is still a compatibility bridge relative to the repo-first workflow, but it is not the source of truth for trusted-clone repo authoring.

## What Each Surface Owns

| Surface | Owns | Avoid putting here |
| --- | --- | --- |
| `AGENTS.md` | repo policy, tier rules, proof expectations, and bridge posture | detailed stage mapping or agent-by-agent repetition |
| `.codex/config.toml` | trusted-clone app wiring, helper registration, MCP setup, hooks feature flags | long workflow policy prose |
| `.codex/agents/*.toml` | narrow helper-role instructions and restrictions | broad repo policy or overlapping role definitions |
| `docs/codex-app-workflow.md` | detailed stage mapping, slash-command guidance, migration notes, and human-plus-agent operating guidance | canonical role prompt text |
| `.agents/skills/*` | BotBrigade workflow behavior and skill entry points | installer-bridge rules |
| `package/install-spec.json` and `package/codex-home/*` | portable global-base files and full-install bridge metadata | trusted-clone repo governance or tracked execution rules |
| `docs/execution/*` and `docs/adr/*` | tracked task memory and durable decisions | reusable role prompts |

## Preferred Setup In The Codex App

1. Open the repo root in the Codex app.
2. Trust the repo so `.codex/config.toml` loads.
3. Run `/status` if you want to confirm that the repo config is active. In surfaces that expose it, `/debug-config` can help troubleshoot config precedence.
4. Choose `Local`, `Worktree`, or `Automation-on-Worktree` using the rules in [`worktree-protocol.md`](worktree-protocol.md).
5. If the thread will stay on a worktree, use **Create branch here** and name it `codex/<task-id>` before broad implementation. Fresh Codex worktree threads start in detached HEAD by default.
6. For `T1` and `T2`, refresh the active tracked execution packet before broad implementation starts:
   - use `docs/execution/tasks/<task-id>/` as the canonical active packet
   - if the branch is `codex/<task-id>`, that task packet is the active packet even before it is bootstrapped
   - treat top-level `docs/execution/*.md` only as a compatibility fallback on non-task branches when no task packet is active
7. Run `./scripts/workflow/preflight.sh` before broad implementation starts. If hooks are supported, let them help, but do not rely on them as the only control path.
8. If a research trigger fires, update `plan.md` and create or refresh `research-note.md` only when the findings materially change the slice.

If the repo is untrusted, or your build does not expose multi-agent tools, use the same workflow in one thread and record `single-thread fallback` plus the reduced confidence.

Important:

- helper agents are explicit choices, not automatic background lanes
- keep one owner in the write lane even when read-only helpers are active
- use the read-only helpers before changing the final workflow design for non-trivial workflow work

## Repo Kit Lifecycle

Use the repo workflow-kit lifecycle when the repo itself needs bootstrap, a health check, or a coherent refresh:

```bash
python3 scripts/package_manager.py init --repo /path/to/repo --source /path/to/codex-global-flow
python3 scripts/package_manager.py doctor --repo /path/to/repo
python3 scripts/package_manager.py upgrade --repo /path/to/repo --source /path/to/codex-global-flow
```

Keep the naming boundary explicit:

- `init` here bootstraps repo workflow surfaces
- `init` here does not create a task packet
- `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...` stays the per-task packet-init surface
- `doctor` checks the repo workflow kit and does not replace `./scripts/workflow/preflight.sh`
- `install` and `install --profile botbrigade-only` remain the user-global install paths

## Operational Modes

| Mode | Best for | Canonical packet |
| --- | --- | --- |
| `Local` | `T0`, or a non-trivial slice you intentionally keep in the main checkout | `docs/execution/tasks/<task-id>/` for `T1` and `T2`; top-level fallback only for compatibility |
| `Worktree` | `T1` or `T2` that needs isolation, handoff, or cleaner review | `docs/execution/tasks/<task-id>/` |
| `Automation-on-Worktree` | background or repeated writing tasks | `docs/execution/tasks/<task-id>/` |

For the detailed rules, use [`worktree-protocol.md`](worktree-protocol.md).

## Naming Conventions

Use one stable lower-case kebab-case task ID.

Map it like this:

- branch: `codex/<task-id>`
- worktree path: `../worktrees/<task-id>`
- execution packet: `docs/execution/tasks/<task-id>/`

Example:

- task ID: `workflow-v2-worktree-ops`
- branch: `codex/workflow-v2-worktree-ops`
- packet: `docs/execution/tasks/workflow-v2-worktree-ops/`

## Bootstrap Flow For New Worktrees

The Codex app docs say local environments can run setup scripts automatically for new worktrees.

Those same docs also say the generated local-environment config lives somewhere under `.codex/` and can be checked into the repo.

This repo does not commit a generated local-environment config file yet, because the current published docs do not name a stable filename or schema for that generated file.

In this repo, use:

```bash
./scripts/workflow/setup-worktree.sh
```

That bootstrap step checks repo workflow-kit surfaces only. It does not require this source repo's workflow tests to exist in the target repo.

If you already know the task ID, you can combine the packet bootstrap and structural validation:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate
```

Then create the task packet:

```bash
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
```

Then validate it:

```bash
./scripts/workflow/validate-worktree.sh --task-id <task-id>
```

Then run the strict pre-implementation check:

```bash
./scripts/workflow/preflight.sh --task-id <task-id>
```

If local environments are unavailable, run those commands manually.

## Practical Codex App Workflow

Use this step-by-step path for a non-trivial task that starts in a worktree:

1. Start the thread in `Worktree`.
2. Let the local-environment setup script run, or run `./scripts/workflow/setup-worktree.sh` manually.
3. Pick a stable task ID.
4. If the task will stay on the worktree, use **Create branch here** and name it `codex/<task-id>`.
5. Run `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate`, or use the separate `init-task-packet.sh` and `validate-worktree.sh` commands.
6. Refresh `working-memory.md` and `plan.md`, then run `./scripts/workflow/preflight.sh --task-id <task-id>`.
7. Stay on the worktree when it can run the project directly. Hand the thread off to `Local` when you need your normal IDE window, your existing dev server, or local-only files that are not checked into Git.

## Progressive Enforcement

This repo uses two enforcement paths:

- hook path
  - `.codex/hooks.json` when hooks are supported in the current Codex build
- fallback path
  - repo scripts that run the same core workflow guard logic

Use these commands directly whenever hooks are missing, disabled, or not trusted yet:

```bash
./scripts/workflow/preflight.sh
./scripts/workflow/audit-workflow.sh
./scripts/workflow/commit-check.sh
./scripts/workflow/ship-check.sh
```

Severity stays proportionate:

- `T0` stays lightweight
- `T1` uses warnings for fix-soon workflow drift such as maintainer-facing release hygiene, but still blocks on missing final proof
- `T2` blocks on missing ADR discipline, rollback notes, stale proof, and release hygiene

When a hook denies a command, treat the denial as a shortcut to the fallback path:

- run the exact `commit-check.sh` or `ship-check.sh` command it names
- fix the first blocking artifact it points at
- rerun the command after the packet is current

Record bypasses in the active `working-memory.md` with:

- `Waiver ID: WF-...`
- `Gate:`
- `Why:`
- `Risk accepted:`

## Readiness Summary

| Moment | What must be true |
| --- | --- |
| Before broad implementation starts | Tier, owner, packet, success criteria, evidence path, research triggers, architecture triggers, ADR state, and any required `T2` rollback or observability notes are explicit. |
| Before another meaningful slice continues | Drift is classified, the packet is current, the milestone continuation decision is explicit, and the last proof plus review say the slice is safe to build on. |
| Before merge or completion | Final review, test evidence, ADR state, rollout notes, waivers, and acceptance-to-evidence traceability are current. |

## Stage Mapping

| Gate | Owner action | Recommended custom agents | Helpful app commands | Required tracked artifacts | Enforcement focus |
| --- | --- | --- | --- | --- | --- |
| `Gate 0 - Classify` | Pick `T0`, `T1`, or `T2`, name the owner, and decide whether a worktree is needed. | `context_keeper` only when resuming a stale task. | `/status`, `/mention` | `working-memory.md` for `T1` and `T2` | advisory hook reminder |
| `Gate 1 - Plan Acceptance` | Write the accepted execution brief, proof path, milestones, ADR path, architecture triggers, and research triggers. | `planner` when you want a second planning lane without opening a second write lane. | `/plan`, `/mention` | `plan.md`, `working-memory.md` | `preflight.sh` |
| `Gate 2 - Challenge` | Pressure-test the framing before implementation locks in, and run current-source checks when a trigger fires. | `clean_slate_reviewer`, `qa_reviewer`, `docs_researcher` when facts may have changed. | `/agent`, `/plan` | `review-report.md` plus `research-note.md` when needed | `audit-workflow.sh` if the packet or review trail looks stale |
| `Gate 3 - Architecture` | Make boundary, compatibility, migration, rollback, observability, and control-surface decisions explicit when a trigger fires. | `architecture_reviewer` as a read-only triggered critic. | `/agent`, `/mention` | ADR under `docs/adr/`, plan updates | ADR check in `preflight.sh`, `commit-check.sh`, and `ship-check.sh` |
| `Gate 4 - Execute Slice` | Implement one meaningful slice and record drift plus milestone continuation. | Stay in the owner lane by default. Use `implementation_worker` only for a clearly bounded delegated slice. | `/diff` | `working-memory.md` | `audit-workflow.sh` for stale packet detection |
| `Gate 5 - Prove And Review` | Validate the slice before piling more work on top. | `qa_reviewer`, `code_reviewer`, `docs_researcher` when external assumptions changed. | `/review`, `/diff`, `/agent` | `test-report.md`, `review-report.md` | commit gate warns or blocks when proof is missing |
| `Gate 6 - Merge And Completion` | Close the acceptance-to-evidence loop, capture retro signals, and decide whether the work should merge or hold. | `code_reviewer` for final blockers, `workflow_steward` after closeout if the task exposed process debt. | `/review`, `/compact`, `/resume` | `review-report.md`, `test-report.md`, rollout note when needed | `ship-check.sh` or hook deny |

When the task is worktree-backed, use the matching files from `docs/execution/tasks/<task-id>/`.

## Agent Intent

- `planner`
  - Gate 1 helper for shaping a resumable plan
- `clean_slate_reviewer`
  - Gate 2 fresh-angle challenge
- `architecture_reviewer`
  - Gate 3 read-only boundary and control-surface reviewer
- `implementation_worker`
  - optional delegated write lane for one bounded slice
- `code_reviewer`
  - Gate 5 and Gate 6 code and merge review
- `qa_reviewer`
  - validation and failure-surface reviewer
- `docs_researcher`
  - current-doc verification lane
- `context_keeper`
  - handoff, resume, and stale-artifact checker
- `workflow_steward`
  - post-task workflow improvement lane for repeated misses, waivers, drift, or escaped defects

## Helper Role Boundaries

| Helper | Use it for | Do not use it for |
| --- | --- | --- |
| `planner` | shaping the accepted brief, evidence plan, and first milestone | architecture sign-off, code review, or external docs verification |
| `clean_slate_reviewer` | challenging framing and hidden risk before implementation locks in | style review, packet hygiene, or ownership of fixes |
| `architecture_reviewer` | boundary, control-surface, compatibility, rollback, and ADR pressure | low-level code review or generic test advice |
| `implementation_worker` | one explicitly delegated write slice under owner control | becoming the owner, widening scope, or rewriting workflow-control surfaces without assignment |
| `qa_reviewer` | minimum high-value proof, failure surfaces, rollback checks, and test-level choices | final merge review or architecture decisions |
| `code_reviewer` | blocker-focused diff review, residual risk, and merge safety | designing the whole proof plan from scratch |
| `docs_researcher` | current primary-source checks for Codex, OpenAI, framework, SDK, or tooling behavior | settling repo policy or architecture decisions alone |
| `context_keeper` | resumability, handoff hygiene, stale-packet detection, and `/compact` prep | code review, product decisions, or workflow redesign |
| `workflow_steward` | post-task workflow improvement when repeated misses or waivers show up | live-task decision making or a second owner lane |

## Research And Recurring Audits

Use the research trigger catalog in [`workflow-research-and-retro.md`](workflow-research-and-retro.md) when the task touches framework choice, architecture, performance, security, migration, testing strategy uncertainty, operator-facing behavior, or other evolving surfaces.

Use [`automation-recipes.md`](automation-recipes.md) when:

- the manual workflow is already stable
- the task is a repeated audit instead of a new design problem
- you can keep the first version read-only or safely isolated in a worktree

## Manual Automation Setup

When a recurring audit is ready to schedule:

1. Open the `Automations` tab in the Codex app.
2. Choose this repo as the project or workspace.
3. Copy a recipe from [`automation-recipes.md`](automation-recipes.md), including its suggested name, cadence, and mode.
4. Keep the first version read-only and findings-only.
5. If the task needs to write, move it to `Worktree` or `Automation-on-Worktree`, give it its own task ID, and keep its packet under `docs/execution/tasks/<task-id>/`.

Current official Codex guidance still fits this repo rule: stabilize the method manually first, then schedule the repeating audit.

## Recommended App Actions

The official docs say actions are configured in the app settings and stored inside `.codex/`, but the current published docs do not name the generated filename.

The same docs say these actions appear in the app top bar and run inside the integrated terminal.

This repo therefore ships the action scripts and commands, not a guessed config file.

Recommended actions:

- `Bootstrap Worktree`
  - `./scripts/workflow/setup-worktree.sh`
- `Bootstrap Task Packet`
  - `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate`
- `Init Task Packet`
  - `./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree`
- `Validate Worktree`
  - `./scripts/workflow/validate-worktree.sh --task-id <task-id>`
- `Workflow Preflight`
  - `./scripts/workflow/preflight.sh --task-id <task-id>`
- `Workflow Audit`
  - `./scripts/workflow/audit-workflow.sh --task-id <task-id>`
- `Workflow Ship Check`
  - `./scripts/workflow/ship-check.sh --task-id <task-id>`
- `Run Repo Tests`
  - `./scripts/workflow/run-repo-tests.sh`

`Run Repo Tests` is optional in a freshly bootstrapped repo. The helper runs `tests/test_*.py` when that suite exists and otherwise reports a clean skip.

## Practical Notes

- Keep one owner in the write lane.
- Use `context_keeper` before a long pause, handoff, or `/compact` so the next agent can restart cleanly.
- In workspace-write mode, `.codex/` and `.agents/` may be treated as protected paths. That is useful for normal implementation work because it keeps workflow-control surfaces from being changed accidentally.
- Use a separate worktree for broad `T2` work, long-running handoff work, or background writing automation.
- Files ignored by `.gitignore` do not move with handoff, so `.botbrigade/` scratch will not travel with the thread.
- Keep `.botbrigade/` scratch-only. If a note matters later, move it into tracked docs immediately.
- Treat `CURRENT_WORK.md` and root `BACKLOG.md` as compatibility pointers only, not live execution boards.

## Migration And Compatibility

| Surface | Status | Notes |
| --- | --- | --- |
| `.codex/config.toml` | keep and author here | canonical repo-scoped Codex app wiring for trusted clones |
| `.codex/agents/*.toml` | keep and author here | canonical Workflow V2 helper-role definitions |
| `.agents/skills/*` | keep and author here | canonical skill source |
| `package/install-spec.json` | keep | installer manifest for the full global bridge |
| `package/codex-home/AGENTS.md` | keep and author here | portable global guidance for the full install |
| `package/codex-home/agents/*.toml` | keep and author here | installer-owned portable helper files |
| `package/codex-home/config.workflow.toml` | keep | installer-owned fragment that merges the portable helper registry into `~/.codex/config.toml` |
| legacy helper names such as `plan_critic`, `reviewer`, `pr_explorer`, and `test_designer` | deprecated | reinstall migrates managed bridge state to the canonical Workflow V2 names |

Bridge guidance:

- the repo-local `.codex/` surface stays the source of truth for new workflow authoring
- the portable global base exists for current full-install users who still want managed global defaults
- bridge notes live in `package/codex-home/README.md` so the bridge can stay documented without taking over repo policy docs

## Mixed Human Plus Agent Collaboration

- A human can stay the owner and still use the same repo-scoped helpers.
- Helper lanes are optional and explicit; they are not automatic background workers.
- If the current build cannot spawn helpers, keep the same gate discipline and record `single-thread fallback`.
- When automation or a helper may write files, give it its own branch, task ID, worktree, and packet instead of sharing the owner's live write lane.
- If an automation must write while you are editing locally, prefer `Automation-on-Worktree`; Local-mode automation can modify files under active local edit.
