from __future__ import annotations

import subprocess
import sys
import tomllib
import unittest
from pathlib import Path


class RepoContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]

    def read_text(self, relative_path: str) -> str:
        return (self.root / relative_path).read_text(encoding="utf-8")

    def read_toml(self, relative_path: str) -> dict:
        return tomllib.loads(self.read_text(relative_path))

    def test_repo_kit_doctor_passes_on_this_repo(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/workflow/repo_kit.py", "doctor"],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertIn("Result: passed", result.stdout)

    def test_repo_keeps_only_the_minimal_surviving_structure(self) -> None:
        required_paths = [
            "AGENTS.md",
            "README.md",
            ".codex/workflow.toml",
            "docs/workflow.md",
            "docs/task-packets.md",
            "docs/adr/ADR-template.md",
            "docs/adr/ADR-0001-workflow-v1-reset.md",
            "docs/adr/ADR-0002-clean-slate-challenge-gate.md",
            "docs/adr/ADR-0003-co-op-trunk-truth-mode.md",
            "docs/execution/templates/working-memory.md",
            "docs/execution/templates/plan.md",
            "docs/execution/templates/research-note.md",
            "docs/execution/templates/review-report.md",
            "docs/execution/templates/test-report.md",
            "docs/execution/templates/backlog.md",
            "docs/execution/templates/release-rollout-note.md",
            "scripts/workflow/common.sh",
            "scripts/workflow/setup-worktree.sh",
            "scripts/workflow/init-task-packet.sh",
            "scripts/workflow/validate-worktree.sh",
            "scripts/workflow/preflight.sh",
            "scripts/workflow/ship-check.sh",
            "scripts/workflow/run-repo-tests.sh",
            "scripts/workflow/sync-check.sh",
            "scripts/workflow/sync_check.py",
            "scripts/workflow/workflow_guard.py",
            "scripts/workflow/repo_kit.py",
        ]
        for relative_path in required_paths:
            with self.subTest(path=relative_path):
                self.assertTrue((self.root / relative_path).exists(), msg=relative_path)

        removed_paths = [
            "CURRENT_WORK.md",
            "BACKLOG.md",
            ".codex/README.md",
            ".codex/hooks.json",
            ".codex/agents/implementation_worker.toml",
            ".codex/agents/workflow_steward.toml",
            "docs/codex-app-workflow.md",
            "docs/worktree-protocol.md",
            "docs/workflow-enforcement.md",
            "docs/workflow-research-and-retro.md",
            "docs/automation-recipes.md",
            "docs/workflow-v2-design.md",
            "docs/workflow-dogfooding.md",
            "docs/execution/working-memory.md",
            "docs/execution/plan.md",
            "docs/execution/research-note.md",
            "docs/execution/review-report.md",
            "docs/execution/test-report.md",
            "docs/execution/backlog.md",
            "docs/execution/release-rollout-note.md",
            "docs/execution/tasks/README.md",
            "scripts/package_manager.py",
            "scripts/install.sh",
            "scripts/install-botbrigade.sh",
            "scripts/uninstall.sh",
            "scripts/uninstall-botbrigade.sh",
            "scripts/workflow/audit-workflow.sh",
            "scripts/workflow/commit-check.sh",
            "scripts/workflow/codex_hook.py",
            "package",
            "skills",
        ]
        for relative_path in removed_paths:
            with self.subTest(path=relative_path):
                self.assertFalse((self.root / relative_path).exists(), msg=relative_path)

    def test_codex_config_registers_only_surviving_agents_and_skills(self) -> None:
        config = self.read_toml(".codex/config.toml")
        agents = config["agents"]
        registered_agent_names = {name for name, value in agents.items() if isinstance(value, dict)}
        expected_agents = {
            "planner",
            "clean_slate_reviewer",
            "architecture_reviewer",
            "code_reviewer",
            "qa_reviewer",
            "docs_researcher",
            "context_keeper",
        }

        self.assertEqual(registered_agent_names, expected_agents)
        self.assertNotIn("codex_hooks", config.get("features", {}))

        skills = config["skills"]["config"]
        skill_paths = {entry["path"] for entry in skills if entry["enabled"]}
        self.assertEqual(
            skill_paths,
            {
                "../.agents/skills/botbrigade",
                "../.agents/skills/botbrigade-plan",
                "../.agents/skills/botbrigade-review",
            },
        )

    def test_canonical_docs_and_skills_do_not_point_back_to_removed_surfaces(self) -> None:
        files_to_check = [
            "README.md",
            "AGENTS.md",
            "docs/workflow.md",
            "docs/task-packets.md",
            ".codex/config.toml",
            ".agents/skills/botbrigade/SKILL.md",
            ".agents/skills/botbrigade-plan/SKILL.md",
            ".agents/skills/botbrigade-review/SKILL.md",
            ".agents/skills/botbrigade/agents/openai.yaml",
        ]
        removed_markers = [
            "package/codex-home",
            "scripts/package_manager.py",
            "docs/codex-app-workflow.md",
            "docs/worktree-protocol.md",
            "docs/workflow-enforcement.md",
            "docs/workflow-research-and-retro.md",
            "docs/automation-recipes.md",
            "docs/workflow-v2-design.md",
            "docs/workflow-dogfooding.md",
            "CURRENT_WORK.md",
            "BACKLOG.md",
            ".codex/hooks.json",
            "implementation_worker",
            "workflow_steward",
            "audit-workflow.sh",
            "commit-check.sh",
        ]

        for relative_path in files_to_check:
            text = self.read_text(relative_path)
            for marker in removed_markers:
                with self.subTest(file=relative_path, marker=marker):
                    self.assertNotIn(marker, text)
