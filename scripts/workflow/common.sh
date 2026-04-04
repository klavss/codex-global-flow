#!/usr/bin/env bash

workflow_repo_root() {
  git rev-parse --show-toplevel 2>/dev/null || {
    echo "Run this command inside the repo." >&2
    exit 1
  }
}

workflow_task_id_regex='^[a-z0-9]+(-[a-z0-9]+)*$'

workflow_validate_task_id() {
  local task_id="$1"

  if [[ -z "$task_id" ]]; then
    echo "Missing --task-id." >&2
    exit 2
  fi

  if [[ ! "$task_id" =~ $workflow_task_id_regex ]]; then
    echo "Task IDs must be lower-case kebab-case, for example: workflow-v2-worktree-ops" >&2
    exit 2
  fi
}

workflow_require_file() {
  local path="$1"

  if [[ ! -f "$path" ]]; then
    echo "Missing required file: $path" >&2
    exit 1
  fi
}

workflow_packet_dir() {
  local repo_root="$1"
  local task_id="$2"

  printf "%s/docs/execution/tasks/%s\n" "$repo_root" "$task_id"
}

workflow_branch_name() {
  local task_id="$1"

  printf "codex/%s\n" "$task_id"
}

workflow_worktree_hint() {
  local task_id="$1"

  printf "../worktrees/%s\n" "$task_id"
}

workflow_current_branch() {
  git symbolic-ref --quiet --short HEAD 2>/dev/null || printf "detached-head\n"
}
