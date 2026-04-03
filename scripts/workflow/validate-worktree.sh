#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "$script_dir/common.sh"

task_id=""
run_tests=0

usage() {
  cat <<'EOF'
Usage: ./scripts/workflow/validate-worktree.sh [--task-id <task-id>] [--run-tests]

Validate that a local checkout or worktree is ready for Workflow V2 work.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --task-id)
      task_id="$2"
      shift 2
      ;;
    --run-tests)
      run_tests=1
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

repo_root="$(workflow_repo_root)"
cd "$repo_root"

workflow_require_file "$repo_root/AGENTS.md"
workflow_require_file "$repo_root/.codex/config.toml"
workflow_require_file "$repo_root/.codex/README.md"
workflow_require_file "$repo_root/docs/worktree-protocol.md"
workflow_require_file "$repo_root/docs/execution/tasks/README.md"
workflow_require_file "$repo_root/scripts/workflow/setup-worktree.sh"
workflow_require_file "$repo_root/scripts/workflow/init-task-packet.sh"
workflow_require_file "$repo_root/scripts/workflow/preflight.sh"
workflow_require_file "$repo_root/scripts/workflow/audit-workflow.sh"
workflow_require_file "$repo_root/scripts/workflow/commit-check.sh"
workflow_require_file "$repo_root/scripts/workflow/ship-check.sh"
workflow_require_file "$repo_root/scripts/workflow/run-repo-tests.sh"

echo "Repo: $repo_root"
current_branch="$(workflow_current_branch)"
echo "Branch: $current_branch"

if [[ -n "$task_id" ]]; then
  workflow_validate_task_id "$task_id"
  packet_dir="$(workflow_packet_dir "$repo_root" "$task_id")"
  expected_branch="$(workflow_branch_name "$task_id")"
  suggested_worktree="$(workflow_worktree_hint "$task_id")"

  for packet_file in working-memory.md plan.md research-note.md review-report.md test-report.md backlog.md release-rollout-note.md; do
    workflow_require_file "$packet_dir/$packet_file"
  done

  echo "Task packet: docs/execution/tasks/$task_id/ ok"
  echo "Suggested branch: $expected_branch"
  echo "Suggested worktree path: $suggested_worktree"

  case "$current_branch" in
    detached-head)
      echo "Branch note: detached-head is normal for a fresh Codex worktree."
      echo "Use Create branch here and name it $expected_branch before long-lived work on the worktree."
      ;;
    "$expected_branch") echo "Branch naming: ok" ;;
    *)
      echo "Branch note: current branch '$current_branch' does not match the recommended '$expected_branch'."
      echo "Continue only if the mismatch is intentional for this checkout."
      ;;
  esac
fi

if [[ "$run_tests" -eq 1 ]]; then
  "$repo_root/scripts/workflow/run-repo-tests.sh"
fi

echo "Workflow V2 validation: ok"
