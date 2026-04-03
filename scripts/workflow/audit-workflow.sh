#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  cat <<'EOF'
Usage: ./scripts/workflow/audit-workflow.sh [--task-id <task-id>] [--tier T0|T1|T2]

Run the advisory workflow audit against the current working tree.
EOF
  exit 0
fi

python3 "$script_dir/workflow_guard.py" audit --advisory "$@"
