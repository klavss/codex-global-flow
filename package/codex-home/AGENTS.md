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

## Editing Policy

- Prefer editing existing files in place.
- For localized changes, prefer patch-style edits such as `apply_patch` when available.
- Do not delete and recreate an existing file for small or moderate edits.
- Read the current file first and generate a minimal diff from the exact current contents.
- Preserve unrelated lines verbatim, including comments, imports, formatting style, and line endings, unless the task requires changing them.
- For existing files, prefer update-style patches over delete-and-recreate replacement.
- Only rewrite a whole file when the file is generated, a formatter or tool rewrites it, the change is a broad mechanical refactor, or patch application fails because the file drifted.
- Do not use shell redirection or temp-file replacement for normal source edits when a patch-style edit will work.
- If a full rewrite is necessary, say why briefly.

## Layering Rule

- Treat this file as portable global guidance only.
- If a repo adds its own instructions, let the repo layer define repo-specific workflow, scripts, governance, and validation rules.
- Do not assume repo-specific paths, docs, or commands exist unless the repo tells you they do.
