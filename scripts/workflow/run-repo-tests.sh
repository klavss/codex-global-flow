#!/usr/bin/env bash
set -euo pipefail

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  cat <<'EOF'
Usage: ./scripts/workflow/run-repo-tests.sh

Run the repo unittest suite when the repo has `tests/test_*.py`.

Fresh repos bootstrapped with the repo workflow kit may not have a `tests/`
directory yet. In that case this helper reports a clean skip.
EOF
  exit 0
fi

repo_root="$(git rev-parse --show-toplevel 2>/dev/null)" || {
  echo "Run this command inside the repo." >&2
  exit 1
}

cd "$repo_root"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required." >&2
  exit 1
fi

tests_dir="$repo_root/tests"
if [[ ! -d "$tests_dir" ]]; then
  echo "No tests/ directory found."
  echo "Fresh repos bootstrapped with the repo workflow kit may not have repo tests yet."
  echo "Result: skipped"
  exit 0
fi

if ! find "$tests_dir" -type f -name 'test_*.py' -print -quit | grep -q .; then
  echo "No unittest files matching tests/**/test_*.py were found."
  echo "Result: skipped"
  exit 0
fi

python3 -m unittest discover -s tests -p 'test_*.py'
