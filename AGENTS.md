Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

Treat work as non-trivial when it spans multiple files or modules, changes architecture or schema, touches framework or tooling-sensitive behavior, or needs careful validation.

For non-trivial software work:

- use `$botbrigade` by default
- keep one owner in the write lane
- use read-only helper agents at the planning and review gates
- validate each meaningful milestone before moving on
- verify current APIs, frameworks, tooling, and best practices when the information may have changed
- prefer repo-local `.botbrigade/` working memory and keep it out of commits by default

For any non-trivial change, even in a single-agent run:

- decide how the change will be proven before coding
- add or update the smallest useful tests for changed behavior; if no test is added, say why explicitly
- prefer the lowest test level that gives real confidence: unit for pure logic, integration for boundaries, end-to-end for critical flows
- cover the happy path and at least one meaningful edge, failure, or regression case when practical
- before closing, check whether docs, examples, `CHANGELOG.md` or another release-history surface, migration notes, or release notes need updates; if none are needed, say that explicitly
- keep the working tree focused; do not mix unrelated edits in the same slice, branch, or commit without saying why
- use multi-agent help for bounded read-only work such as plan critique, docs research, testing strategy, or triage when it shortens the critical path
- avoid parallel write work on the same surface unless the ownership split is explicit and the user asked for it
- keep commits focused and readable; each commit should describe one coherent slice and why it exists
- do not hide unrelated cleanup or refactors inside a feature commit unless you say so explicitly

Design for change, control, and testability:

- prefer small modules and clear seams over large intertwined edits
- keep pure decision logic separate from framework glue, I/O, and network calls when practical
- prefer thin adapters around external services and unstable APIs
- prefer configuration-driven behavior when it improves testability, rollback, comparison, or operator control
- reuse existing config surfaces before inventing new flags or knobs
- keep config predictable: centralize switches, thresholds, and modes instead of scattering magic values
- do not add abstraction, flags, or config layers that only serve a one-off case

Planning and tracking documents:

- use `BACKLOG.md` only for deferred work that is intentionally not being handled in the current slice
- use `CURRENT_WORK.md` as the active temporary board for the current slice or thread
- if either file is missing and the work is non-trivial, create it
- keep `CURRENT_WORK.md` focused on:
  - active tasks
  - completion status
  - decisions and course corrections
  - exit criteria
- when a task is completed, mark it completed or remove it from `CURRENT_WORK.md`
- when a task is deferred, move it to `BACKLOG.md`
- when the current slice is finished and committed, clear or remove `CURRENT_WORK.md`
- prefer keeping `CURRENT_WORK.md` out of commits by default unless the repo explicitly uses checked-in execution boards

Keep the workflow lightweight for trivial tasks.

Use the companion skills when the user explicitly wants one stage only:

- `$botbrigade-plan`
- `$botbrigade-review`
