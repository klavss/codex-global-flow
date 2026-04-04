# Codex Stack Mapping

BotBrigade keeps its workflow identity, but Codex should execute it with real helpers and real gate behavior.

## Owner And Lanes

- `Lead`: the owner in the main thread. Owns plan, write lane, gate decisions, and final closeout.
- `Planner`: planning work performed by the owner before and after plan acceptance. The read-only `planner` helper is the optional second planning lane.
- `Plan Reviewer`: the read-only `clean_slate_reviewer` helper.
- `Architecture Reviewer`: the read-only `architecture_reviewer` helper for triggered boundary work.
- `Builder`: implementation slices in the write lane. Prefer the owner thread unless the owner explicitly hands one bounded slice to `implementation_worker`.
- `Validator`: validation design informed by the read-only `qa_reviewer` helper.
- `Reviewer` and `Finaliser`: evidence from `code_reviewer` and `docs_researcher` feeds the decision.
- `Context Keeper`: the read-only `context_keeper` helper for resumability, handoff packets, and stale-artifact checks.
- `Workflow Steward`: post-task workflow improvement lane, not part of the normal write path.

Repo-scoped `.codex/config.toml` and `.codex/agents/*.toml` are canonical in trusted clones. `package/codex-home/*` stays only as a temporary compatibility bridge for the older global-install path, but it now installs the same canonical Workflow V2 helper names and migrates older installs on reinstall.

When the task is worktree-backed, the task packet under `docs/execution/tasks/<task-id>/` becomes the continuity packet that helpers should read.

## Required Challenge Gate For T1 And T2

Spawn these fresh read-only helpers in parallel:

- `clean_slate_reviewer`
- `docs_researcher`
- `qa_reviewer`

Their jobs:

- `clean_slate_reviewer`: attack hidden complexity, rollback gaps, migrations, edge cases, and weak framing
- `docs_researcher`: verify current framework, API, SDK, and tooling behavior with MCP docs first and live web when needed
- `qa_reviewer`: define the minimum high-value validation set, anti-cases, and observability or rollback checks when they matter

The challenge gate passes only when:

- the accepted plan is explicit
- risky assumptions are either verified or clearly marked
- the proof, rollback, and research story are credible

## Conditional Architecture Gate

Spawn `architecture_reviewer` when the task changes:

- workflow or repo operating rules
- install or uninstall behavior
- shared config shape
- module boundaries
- migrations, rollback rules, or other high-blast-radius surfaces

The architecture gate passes only when:

- the boundary decision is explicit
- the ADR or architecture note path is recorded
- stability constraints and rejected options are captured

Use `context_keeper` after the architecture gate if the decision changes what later agents need to resume the task safely.
Use `docs/worktree-protocol.md` when the task needs a dedicated branch, a task packet, or handoff between local and worktree.

## Fresh-Slate Packet

Give read-only helpers a compact packet instead of a conclusion-heavy transcript:

- raw request
- accepted execution brief
- current plan or diff
- relevant files, commands, or docs
- open questions
- requested output format

Fresh-slate does not mean context-free. It means the helper gets the facts it needs without inheriting the owner's confidence by accident.

## Required Prove And Review Gate

After each meaningful write slice for `T1` and `T2`, use fresh read-only helpers when available:

- `qa_reviewer`
- `code_reviewer`
- `docs_researcher` when the slice changed framework, API, version, build, infra, or tooling assumptions

The slice gate passes only when:

- the slice has evidence of validation
- findings are fixed, accepted, or explicitly waived
- the drift class is current
- the next slice would not be building on sand

## Merge And Completion Gate

Do not ship on vibe. Use evidence:

- acceptance criteria traced to proof
- current docs verification for unstable external behavior
- review findings and their resolution
- ADR and rollout-note state when required
- rollback owner and stop condition for `T2`
- residual risks that remain open
- `context_keeper` packet freshness when the task changed hands or paused for a while
