# Codex Stack Mapping

BotBrigade keeps its workflow identity, but Codex should execute it with real subagents and real gate behavior.

## Owner And Lanes

- `Lead`: the owner in the main thread. Owns plan, write lane, gate decisions, and final closeout.
- `Planner`: planning work performed by the owner before and after the plan gate.
- `Plan Reviewer`: the read-only `plan_critic` custom agent.
- `Builder`: implementation slices in the write lane. Prefer the owner thread unless the user explicitly asks for delegated workers.
- `Validator`: validation design informed by the read-only `test_designer` custom agent.
- `Reviewer` and `Finaliser`: evidence from `pr_explorer`, `reviewer`, and `docs_researcher` feeds the decision.

## Required Ready And Plan Gate

Before the plan is accepted, confirm:

- the repo state is known
- the bootstrap command is known
- the baseline validation command is known
- at least one happy path or health path exists

Spawn these fresh read-only agents in parallel:

- `plan_critic`
- `docs_researcher`
- `test_designer`

Their jobs:

- `plan_critic`: attack hidden complexity, rollback gaps, migrations, edge cases, and weak framing
- `docs_researcher`: verify current framework, API, SDK, and tooling behavior with MCP docs first and live web when needed
- `test_designer`: define the minimum high-value validation set and anti-cases

The plan gate passes only when:

- the canonical plan is explicit
- risky assumptions are either verified or clearly marked
- the validation and rollback story are credible
- open questions are small enough to carry safely

## Fresh-Slate Packet

Give read-only helpers a compact packet instead of a conclusion-heavy transcript:

- raw request
- execution brief
- success criteria and constraints
- current plan or diff
- relevant files, commands, or docs
- open questions
- requested output format

Fresh-slate does not mean context-free. It means the helper gets the facts it needs without inheriting the owner's confidence by accident.

## Required Slice Review Gate

After each meaningful write slice, spawn these fresh read-only agents:

- `pr_explorer`
- `reviewer`
- `docs_researcher` when the slice changed framework, API, version, build, infra, or tooling assumptions

Their jobs:

- `pr_explorer`: map codepaths and blast radius quickly
- `reviewer`: find correctness, regression, security, data-integrity, and maintainability problems
- `docs_researcher`: re-check unstable claims against current docs

The slice gate passes only when:

- the slice has evidence of validation
- findings are fixed, accepted, or explicitly waived with a reason
- the status and risk register are current

## Final Ship Decision

Do not ship on vibe. Use evidence:

- verified behavior from tests, commands, or manual checks
- current docs verification for changed APIs, frameworks, or tooling assumptions
- review findings and their resolution
- residual risks that remain open
