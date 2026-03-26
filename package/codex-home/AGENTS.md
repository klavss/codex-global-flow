Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

Treat work as non-trivial when it spans multiple files or modules, changes architecture or schema, touches framework or tooling-sensitive behavior, or needs careful validation.

For non-trivial software work:

- use `$botbrigade` by default
- keep one owner in the write lane
- use read-only helper agents at the planning and review gates
- validate each meaningful milestone before moving on
- verify current APIs, frameworks, tooling, and best practices when the information may have changed
- prefer repo-local `.botbrigade/` working memory and keep it out of commits by default

Keep the workflow lightweight for trivial tasks.

Use the companion skills when the user explicitly wants one stage only:

- `$botbrigade-plan`
- `$botbrigade-review`

Legacy aliases `bb-plan` and `bb-review` are still supported.
