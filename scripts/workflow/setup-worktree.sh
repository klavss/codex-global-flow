#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "$script_dir/common.sh"

task_id=""
tier="T1"
validate_after=0
dry_run=0

usage() {
  cat <<'EOF'
Usage: ./scripts/workflow/setup-worktree.sh --task-id <task-id> [--tier T1|T2] [--validate] [--dry-run]

Prepare a checkout for non-trivial task work.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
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

workflow_validate_task_id "$task_id"

case "$tier" in
  T1|T2) ;;
  *)
    echo "Tier must be T1 or T2." >&2
    exit 2
    ;;
esac

repo_root="$(workflow_repo_root)"
cd "$repo_root"

workflow_require_file "$repo_root/AGENTS.md"
workflow_require_file "$repo_root/.codex/config.toml"
workflow_require_file "$repo_root/.codex/workflow.toml"
workflow_require_file "$repo_root/docs/workflow.md"
workflow_require_file "$repo_root/docs/task-packets.md"
workflow_require_file "$repo_root/docs/execution/templates/working-memory.md"
workflow_require_file "$repo_root/docs/execution/templates/plan.md"
workflow_require_file "$repo_root/docs/execution/templates/research-note.md"
workflow_require_file "$repo_root/docs/execution/templates/review-report.md"
workflow_require_file "$repo_root/docs/execution/templates/test-report.md"
workflow_require_file "$repo_root/docs/execution/templates/backlog.md"
workflow_require_file "$repo_root/docs/execution/templates/release-rollout-note.md"
workflow_require_file "$repo_root/scripts/workflow/init-task-packet.sh"
workflow_require_file "$repo_root/scripts/workflow/validate-worktree.sh"
workflow_require_file "$repo_root/scripts/workflow/sync-check.sh"

if ! command -v git >/dev/null 2>&1; then
  echo "git is required." >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required." >&2
  exit 1
fi

current_branch="$(workflow_current_branch)"
expected_branch="$(workflow_branch_name "$task_id")"
suggested_worktree="$(workflow_worktree_hint "$task_id")"

if [[ "$dry_run" -eq 0 ]]; then
  mkdir -p "$repo_root/docs/execution/tasks"
  "$repo_root/scripts/workflow/init-task-packet.sh" --task-id "$task_id" --tier "$tier"
fi

echo "Workflow checkout bootstrap: ok"
echo "Repo: $repo_root"
echo "Branch: $current_branch"
echo "Task packet: docs/execution/tasks/$task_id/"
echo "Suggested branch: $expected_branch"
echo "Suggested worktree path: $suggested_worktree"

case "$current_branch" in
  detached-head)
    echo "Branch note: detached HEAD is normal for a fresh Codex worktree."
    echo "Create branch $expected_branch here before long-lived work."
    ;;
  "$expected_branch") echo "Branch naming: ok" ;;
  *)
    echo "Branch note: current branch '$current_branch' does not match the recommended '$expected_branch'."
    echo "Continue only if that mismatch is intentional."
    ;;
esac

if [[ "$validate_after" -eq 1 && "$dry_run" -eq 0 ]]; then
  echo
  "$repo_root/scripts/workflow/validate-worktree.sh" --task-id "$task_id"
fi

echo
echo "Next steps:"
echo "1. Refresh docs/execution/tasks/$task_id/working-memory.md and plan.md"
echo "2. Run ./scripts/workflow/preflight.sh --task-id $task_id"
echo "3. In co-op repos, run ./scripts/workflow/sync-check.sh start before broad implementation"
echo "4. Run ./scripts/workflow/run-repo-tests.sh when repo tests exist"
echo
echo "Tracked task packets are the only shared memory for non-trivial work."
