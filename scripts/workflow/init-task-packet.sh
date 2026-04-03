#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "$script_dir/common.sh"

task_id=""
tier="T1"
mode="worktree"
force=0
dry_run=0

usage() {
  cat <<'EOF'
Usage: ./scripts/workflow/init-task-packet.sh --task-id <task-id> [--tier T1|T2] [--mode local|worktree|automation-worktree] [--force] [--dry-run]

Create a tracked execution packet for a Workflow V2 task.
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
    --mode)
      mode="$2"
      shift 2
      ;;
    --force)
      force=1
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
  T0|T1|T2) ;;
  *)
    echo "Tier must be T0, T1, or T2." >&2
    exit 2
    ;;
esac

case "$mode" in
  local|worktree|automation-worktree) ;;
  *)
    echo "Unsupported mode: $mode" >&2
    exit 2
    ;;
esac

repo_root="$(workflow_repo_root)"
packet_dir="$(workflow_packet_dir "$repo_root" "$task_id")"

declare -a packet_files=(
  "working-memory.md"
  "plan.md"
  "research-note.md"
  "review-report.md"
  "test-report.md"
  "backlog.md"
  "release-rollout-note.md"
)

if [[ "$dry_run" -eq 0 ]]; then
  mkdir -p "$packet_dir"
fi

for packet_file in "${packet_files[@]}"; do
  source_file="$repo_root/docs/execution/templates/$packet_file"
  target_file="$packet_dir/$packet_file"

  workflow_require_file "$source_file"

  if [[ -e "$target_file" && "$force" -ne 1 ]]; then
    continue
  fi

  if [[ "$dry_run" -eq 0 ]]; then
    cp "$source_file" "$target_file"
  fi
done

echo "Task packet ready: docs/execution/tasks/$task_id/"
echo "Tier: $tier"
echo "Mode: $mode"
echo "Suggested branch: $(workflow_branch_name "$task_id")"
echo "Suggested worktree path: $(workflow_worktree_hint "$task_id")"
echo
echo "The task packet is the canonical shared memory for this task."
echo "Local .botbrigade scratch is optional and non-canonical."
echo
echo "Before broad implementation starts, refresh:"
echo "- docs/execution/tasks/$task_id/working-memory.md"
echo "- docs/execution/tasks/$task_id/plan.md"
echo "- docs/execution/tasks/$task_id/research-note.md when a research trigger changes the plan or ADR path"
if [[ "$tier" == "T2" ]]; then
  echo "- docs/adr/ for the required ADR"
fi
