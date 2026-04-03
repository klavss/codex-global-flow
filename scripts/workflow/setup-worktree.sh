#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "$script_dir/common.sh"

mode="worktree"
task_id=""
tier="T1"
validate_after=0
dry_run=0

usage() {
  cat <<'EOF'
Usage: ./scripts/workflow/setup-worktree.sh [--mode local|worktree|automation-worktree] [--task-id <task-id>] [--tier T0|T1|T2] [--validate] [--dry-run]

Prepare a checkout for Workflow V2 worktree-safe execution.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mode)
      mode="$2"
      shift 2
      ;;
    --task-id)
      task_id="$2"
      shift 2
      ;;
    --tier)
      tier="$2"
      shift 2
      ;;
    --validate)
      validate_after=1
      shift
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

case "$tier" in
  T0|T1|T2) ;;
  *)
    echo "Tier must be T0, T1, or T2." >&2
    exit 2
    ;;
esac

if [[ -n "$task_id" ]]; then
  workflow_validate_task_id "$task_id"
fi

repo_root="$(workflow_repo_root)"
cd "$repo_root"

workflow_require_file "$repo_root/AGENTS.md"
workflow_require_file "$repo_root/.codex/config.toml"
workflow_require_file "$repo_root/.codex/README.md"
workflow_require_file "$repo_root/docs/worktree-protocol.md"
workflow_require_file "$repo_root/docs/execution/tasks/README.md"
workflow_require_file "$repo_root/docs/execution/templates/working-memory.md"
workflow_require_file "$repo_root/docs/execution/templates/plan.md"
workflow_require_file "$repo_root/docs/execution/templates/research-note.md"
workflow_require_file "$repo_root/docs/execution/templates/review-report.md"
workflow_require_file "$repo_root/docs/execution/templates/test-report.md"
workflow_require_file "$repo_root/docs/execution/templates/backlog.md"
workflow_require_file "$repo_root/docs/execution/templates/release-rollout-note.md"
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
  mkdir -p "$repo_root/docs/execution/tasks"
fi

current_branch="$(workflow_current_branch)"

if [[ "$dry_run" -eq 0 && -n "$task_id" ]]; then
  "$repo_root/scripts/workflow/init-task-packet.sh" --task-id "$task_id" --tier "$tier" --mode "$mode"
fi

echo "Workflow V2 checkout bootstrap: ok"
echo "Mode: $mode"
echo "Repo: $repo_root"
echo "Branch: $current_branch"

if [[ -n "$task_id" ]]; then
  expected_branch="$(workflow_branch_name "$task_id")"
  suggested_worktree="$(workflow_worktree_hint "$task_id")"
  echo "Suggested branch: $expected_branch"
  echo "Suggested worktree path: $suggested_worktree"

  case "$current_branch" in
    detached-head)
      echo "Branch note: fresh Codex worktrees start in detached HEAD."
      echo "If you plan to keep working on this worktree, use Create branch here and name it $expected_branch."
      ;;
    "$expected_branch") echo "Branch naming: ok" ;;
    *)
      echo "Branch note: current branch '$current_branch' does not match the recommended '$expected_branch'."
      echo "Continue only if that mismatch is intentional for this checkout."
      ;;
  esac
fi

echo
if [[ -n "$task_id" && "$validate_after" -eq 1 && "$dry_run" -eq 0 ]]; then
  "$repo_root/scripts/workflow/validate-worktree.sh" --task-id "$task_id"
fi

echo "Next steps:"
if [[ -z "$task_id" ]]; then
  echo "1. Pick a task ID, for example: workflow-v2-worktree-ops"
  echo "2. Create the task packet:"
  echo "   ./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier $tier --mode $mode"
  echo "3. Validate the packet:"
  echo "   ./scripts/workflow/validate-worktree.sh --task-id <task-id>"
  echo "4. Run the repo test suite when the slice is ready:"
  echo "   ./scripts/workflow/run-repo-tests.sh"
else
  echo "1. Refresh docs/execution/tasks/$task_id/working-memory.md and plan.md"
  echo "2. Run the strict workflow preflight:"
  echo "   ./scripts/workflow/preflight.sh --task-id $task_id"
  echo "3. Run the repo test suite when the slice is ready:"
  echo "   ./scripts/workflow/run-repo-tests.sh"
fi
echo
echo "Tracked task packets are the canonical shared memory for this path."
echo "If you want optional local scratch, create .botbrigade yourself."
