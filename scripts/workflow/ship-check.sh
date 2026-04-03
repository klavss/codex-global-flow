#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  cat <<'EOF'
Usage: ./scripts/workflow/ship-check.sh [--task-id <task-id>] [--tier T0|T1|T2]

Run the final workflow ship check.
EOF
  exit 0
fi

python3 "$script_dir/workflow_guard.py" ship "$@"
