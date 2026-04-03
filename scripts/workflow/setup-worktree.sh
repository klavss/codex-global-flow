#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "$script_dir/common.sh"

mode="worktree"
dry_run=0

usage() {
  cat <<'EOF'
Usage: ./scripts/workflow/setup-worktree.sh [--mode local|worktree|automation-worktree] [--dry-run]

Prepare a checkout for Workflow V2 worktree-safe execution.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mode)
      mode="$2"
      shift 2
      ;;
    --dry-run)
      dry_run=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

case "$mode" in
  local|worktree|automation-worktree) ;;
  *)
    echo "Unsupported mode: $mode" >&2
    exit 2
    ;;
esac

repo_root="$(workflow_repo_root)"
cd "$repo_root"

workflow_require_file "$repo_root/AGENTS.md"
workflow_require_file "$repo_root/.codex/config.toml"
workflow_require_file "$repo_root/docs/execution/templates/working-memory.md"
workflow_require_file "$repo_root/docs/execution/templates/plan.md"
workflow_require_file "$repo_root/scripts/workflow/init-task-packet.sh"
workflow_require_file "$repo_root/scripts/workflow/validate-worktree.sh"
workflow_require_file "$repo_root/tests/test_workflow_integrity.py"

if ! command -v git >/dev/null 2>&1; then
  echo "git is required." >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required." >&2
  exit 1
fi

if [[ "$dry_run" -eq 0 ]]; then
  mkdir -p "$repo_root/.botbrigade"
  mkdir -p "$repo_root/docs/execution/tasks"
fi

echo "Workflow V2 checkout bootstrap: ok"
echo "Mode: $mode"
echo "Repo: $repo_root"
echo "Branch: $(workflow_current_branch)"
echo
echo "Next steps:"
echo "1. Pick a task ID, for example: workflow-v2-worktree-ops"
echo "2. Create the task packet:"
echo "   ./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode $mode"
echo "3. Validate the packet:"
echo "   ./scripts/workflow/validate-worktree.sh --task-id <task-id>"
echo "4. Run the repo test suite when the slice is ready:"
echo "   ./scripts/workflow/run-repo-tests.sh"
