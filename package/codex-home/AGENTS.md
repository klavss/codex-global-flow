# Portable Global Defaults

Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

Keep this file portable. It should describe reusable working agreements, not repo-specific paths, scripts, or workflow files.

## Working Agreements

- Prefer clear, beginner-friendly explanations.
- State tradeoffs plainly and keep examples short.
- For non-trivial software work, use `$botbrigade` by default when it is available.
- Keep one owner in the write lane.
- Decide how the change will be proven before coding.
- Add or update the smallest useful tests for changed behavior. If no test is added, say why explicitly.
- Prefer the lowest test level that gives real confidence.
- Verify current APIs, frameworks, tooling, and best practices when the information may have changed.
- Keep commits focused and readable. Do not hide unrelated cleanup or refactors inside a feature change without saying so.
- Prefer explicitness over cleverness when a decision affects safety, migration, or operator understanding.

## Layering Rule

- Treat this file as portable global guidance only.
- If a repo adds its own instructions, let the repo layer define repo-specific workflow, scripts, governance, and validation rules.
- Do not assume repo-specific paths, docs, or commands exist unless the repo tells you they do.
