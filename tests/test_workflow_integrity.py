from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path


class WorkflowIntegrityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]

    def read_text(self, relative_path: str) -> str:
        return (self.root / relative_path).read_text(encoding="utf-8")

    def read_toml(self, relative_path: str) -> dict:
        return tomllib.loads(self.read_text(relative_path))

    def load_workflow_guard(self):
        module_path = self.root / "scripts" / "workflow" / "workflow_guard.py"
        spec = importlib.util.spec_from_file_location("workflow_guard_for_tests", module_path)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module

    def copy_file(self, source_relative: str, dest_root: Path, dest_relative: str | None = None) -> None:
        source = self.root / source_relative
        destination = dest_root / (dest_relative or source_relative)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    def test_required_workflow_files_exist(self) -> None:
        required_files = [
            "docs/execution/README.md",
            "docs/execution/working-memory.md",
            "docs/execution/plan.md",
            "docs/execution/research-note.md",
            "docs/execution/review-report.md",
            "docs/execution/test-report.md",
            "docs/execution/backlog.md",
            "docs/execution/release-rollout-note.md",
            "docs/execution/tasks/README.md",
            "docs/execution/templates/working-memory.md",
            "docs/execution/templates/plan.md",
            "docs/execution/templates/research-note.md",
            "docs/execution/templates/review-report.md",
            "docs/execution/templates/test-report.md",
            "docs/execution/templates/backlog.md",
            "docs/execution/templates/release-rollout-note.md",
            "docs/worktree-protocol.md",
            "docs/workflow-enforcement.md",
            "docs/workflow-research-and-retro.md",
            "docs/automation-recipes.md",
            "docs/workflow-dogfooding.md",
            "docs/adr/ADR-template.md",
            "docs/adr/ADR-0001-canonical-execution-artifacts.md",
            "docs/adr/ADR-0002-tiered-workflow-gates-and-governance.md",
            "docs/adr/ADR-0003-repo-scoped-codex-config-and-agent-topology.md",
            "docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md",
            "docs/adr/ADR-0005-progressive-enforcement-hooks-and-fallbacks.md",
            "docs/adr/ADR-0006-research-retro-and-automation-audits.md",
            "docs/adr/ADR-0008-install-bridge-helper-topology-and-manifest-migration.md",
            "docs/adr/ADR-0009-portable-global-base-and-repo-workflow-boundary.md",
            "docs/adr/ADR-0010-task-packets-are-the-canonical-non-trivial-packet.md",
            "docs/codex-app-workflow.md",
            ".codex/config.toml",
            ".codex/hooks.json",
            ".codex/README.md",
            ".codex/agents/planner.toml",
            ".codex/agents/clean_slate_reviewer.toml",
            ".codex/agents/architecture_reviewer.toml",
            ".codex/agents/implementation_worker.toml",
            ".codex/agents/code_reviewer.toml",
            ".codex/agents/qa_reviewer.toml",
            ".codex/agents/docs_researcher.toml",
            ".codex/agents/context_keeper.toml",
            ".codex/agents/workflow_steward.toml",
            "scripts/workflow/common.sh",
            "scripts/workflow/setup-worktree.sh",
            "scripts/workflow/init-task-packet.sh",
            "scripts/workflow/validate-worktree.sh",
            "scripts/workflow/workflow_guard.py",
            "scripts/workflow/codex_hook.py",
            "scripts/workflow/preflight.sh",
            "scripts/workflow/audit-workflow.sh",
            "scripts/workflow/commit-check.sh",
            "scripts/workflow/ship-check.sh",
            "scripts/workflow/run-repo-tests.sh",
            "package/codex-home/AGENTS.md",
            "package/codex-home/config.workflow.toml",
            "package/codex-home/agents/planner.toml",
            "package/codex-home/agents/clean_slate_reviewer.toml",
            "package/codex-home/agents/architecture_reviewer.toml",
            "package/codex-home/agents/implementation_worker.toml",
            "package/codex-home/agents/code_reviewer.toml",
            "package/codex-home/agents/qa_reviewer.toml",
            "package/codex-home/agents/docs_researcher.toml",
            "package/codex-home/agents/context_keeper.toml",
            "package/codex-home/agents/workflow_steward.toml",
            "package/codex-home/README.md",
        ]
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((self.root / relative_path).exists(), msg=relative_path)

    def test_root_agents_and_install_bridge_share_the_repo_first_contract(self) -> None:
        root_agents = self.read_text("AGENTS.md")
        global_agents = self.read_text("package/codex-home/AGENTS.md")
        install_spec = json.loads(self.read_text("package/install-spec.json"))
        managed_codex_sources = [
            link["source"]
            for link in install_spec["managed_links"]
            if link["target"].startswith("~/.codex/")
        ]

        self.assertEqual(install_spec["managed_links"][0]["source"], "package/codex-home/AGENTS.md")
        self.assertIn("docs/execution/working-memory.md", root_agents)
        self.assertIn("docs/execution/plan.md", root_agents)
        self.assertIn("docs/execution/research-note.md", root_agents)
        self.assertIn("docs/execution/tasks/<task-id>/", root_agents)
        self.assertIn("docs/worktree-protocol.md", root_agents)
        self.assertIn("docs/workflow-research-and-retro.md", root_agents)
        self.assertIn("docs/automation-recipes.md", root_agents)
        self.assertIn("./scripts/workflow/setup-worktree.sh", root_agents)
        self.assertIn("./scripts/workflow/validate-worktree.sh --task-id <task-id>", root_agents)
        self.assertIn(".codex/config.toml", root_agents)
        self.assertIn(".codex/agents/*.toml", root_agents)
        self.assertIn("docs/codex-app-workflow.md", root_agents)
        self.assertIn("detailed stage-to-agent mapping", root_agents)
        self.assertIn(".agents/skills/*", root_agents)
        self.assertIn("compatibility bridge", root_agents)
        self.assertIn("canonical active packet for `T1` and `T2`", root_agents)
        self.assertIn("compatibility fallback on non-task branches when no task packet is active", root_agents)
        self.assertIn("if the current branch is `codex/<task-id>`, that task packet is the active packet even before it is bootstrapped", root_agents)
        self.assertIn("do not put active task state there", root_agents)
        self.assertNotIn("CURRENT_WORK.md as the active temporary board", root_agents)
        self.assertIn("portable global guidance only", global_agents.lower())
        self.assertIn("## Editing Policy", global_agents)
        self.assertIn("apply_patch", global_agents)
        self.assertIn("Do not delete and recreate an existing file", global_agents)
        self.assertIn("If a full rewrite is necessary", global_agents)
        self.assertIn("repo adds its own instructions", global_agents)
        self.assertIn("$botbrigade", global_agents)
        self.assertNotIn("docs/execution/", global_agents)
        self.assertNotIn("scripts/workflow/", global_agents)
        self.assertNotIn("codex/<task-id>", global_agents)
        self.assertNotIn(".codex/hooks.json", global_agents)
        self.assertNotIn("AGENTS.md", managed_codex_sources)
        self.assertNotIn(".codex/agents/planner.toml", managed_codex_sources)

    def test_repo_scoped_codex_config_registers_expected_agents_and_skills(self) -> None:
        config_text = self.read_text(".codex/config.toml")
        config = self.read_toml(".codex/config.toml")
        agents = config["agents"]
        registered_agent_names = {name for name, value in agents.items() if isinstance(value, dict)}
        expected_agents = {
            "planner",
            "clean_slate_reviewer",
            "architecture_reviewer",
            "implementation_worker",
            "code_reviewer",
            "qa_reviewer",
            "docs_researcher",
            "context_keeper",
            "workflow_steward",
        }

        self.assertEqual(agents["max_depth"], 1)
        self.assertEqual(agents["max_threads"], 6)
        self.assertEqual(registered_agent_names, expected_agents)
        self.assertEqual(config["review_model"], "gpt-5.4")
        self.assertEqual(config["plan_mode_reasoning_effort"], "high")
        self.assertEqual(config["project_doc_max_bytes"], 65536)
        self.assertTrue(config["features"]["multi_agent"])
        self.assertTrue(config["features"]["codex_hooks"])
        self.assertIn("openaiDeveloperDocs", config["mcp_servers"])
        self.assertIn("context7", config["mcp_servers"])
        self.assertIn("#:schema https://developers.openai.com/codex/config-schema.json", config_text)

        for agent_name in expected_agents:
            config_file = agents[agent_name]["config_file"]
            with self.subTest(agent=agent_name):
                self.assertTrue((self.root / ".codex" / config_file).exists())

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

    def test_repo_scoped_agent_files_are_narrow_and_guarded(self) -> None:
        read_only_agents = {
            "planner",
            "clean_slate_reviewer",
            "architecture_reviewer",
            "code_reviewer",
            "qa_reviewer",
            "docs_researcher",
            "context_keeper",
            "workflow_steward",
        }

        for agent_name in read_only_agents:
            data = self.read_toml(f".codex/agents/{agent_name}.toml")
            with self.subTest(agent=agent_name):
                self.assertEqual(data["sandbox_mode"], "read-only")
                self.assertEqual(data["approval_policy"], "untrusted")
                self.assertFalse(data["features"]["multi_agent"])
                self.assertIn("read-only", data["developer_instructions"].lower())

        implementation_worker = self.read_toml(".codex/agents/implementation_worker.toml")
        self.assertEqual(implementation_worker["sandbox_mode"], "workspace-write")
        self.assertEqual(implementation_worker["approval_policy"], "on-request")
        self.assertFalse(implementation_worker["features"]["multi_agent"])
        self.assertIn("optional delegated write lane", implementation_worker["developer_instructions"])
        self.assertIn("Prefer in-place edits.", implementation_worker["developer_instructions"])
        self.assertIn("delete-and-recreate replacement", implementation_worker["developer_instructions"])
        self.assertIn("If you rewrite a file, say why in your handoff.", implementation_worker["developer_instructions"])

        docs_researcher = self.read_toml(".codex/agents/docs_researcher.toml")
        self.assertEqual(docs_researcher["web_search"], "live")
        self.assertIn("official OpenAI docs", docs_researcher["developer_instructions"])

    def test_packaged_portable_agents_match_repo_contract_without_repo_only_leakage(self) -> None:
        repo_agents_dir = self.root / ".codex" / "agents"
        packaged_agents_dir = self.root / "package" / "codex-home" / "agents"
        repo_agent_names = sorted(path.name for path in repo_agents_dir.glob("*.toml"))
        packaged_agent_names = sorted(path.name for path in packaged_agents_dir.glob("*.toml"))
        repo_only_markers = [
            "docs/execution/",
            "scripts/workflow/",
            "docs/adr/",
            "docs/worktree-protocol.md",
            ".codex/config.toml",
            "codex/<task-id>",
        ]

        self.assertEqual(packaged_agent_names, repo_agent_names)

        for agent_name in repo_agent_names:
            packaged_relative = f"package/codex-home/agents/{agent_name}"
            with self.subTest(agent=agent_name):
                self.assertEqual(
                    self.read_toml(packaged_relative),
                    self.read_toml(f".codex/agents/{agent_name}"),
                )
                packaged_text = self.read_text(packaged_relative)
                for marker in repo_only_markers:
                    self.assertNotIn(marker, packaged_text)

    def test_botbrigade_skill_and_codex_mapping_use_repo_scoped_agents(self) -> None:
        skill_text = self.read_text(".agents/skills/botbrigade/SKILL.md")
        prompt_text = self.read_text(".agents/skills/botbrigade/agents/openai.yaml")
        codex_stack = self.read_text(".agents/skills/botbrigade/references/codex-stack.md")
        gates_text = self.read_text(".agents/skills/botbrigade/references/gates.md")
        plan_skill_text = self.read_text(".agents/skills/botbrigade-plan/SKILL.md")
        review_skill_text = self.read_text(".agents/skills/botbrigade-review/SKILL.md")

        expected_new_terms = [
            ".codex/config.toml",
            "clean_slate_reviewer",
            "qa_reviewer",
            "code_reviewer",
            "context_keeper",
            "docs/execution/tasks/<task-id>/",
            "docs/worktree-protocol.md",
            "compatibility bridge",
        ]
        for text_name, text in {
            "skill": skill_text,
            "prompt": prompt_text,
            "stack": codex_stack,
        }.items():
            for term in expected_new_terms:
                with self.subTest(text=text_name, term=term):
                    self.assertIn(term, text)

        self.assertIn("clean_slate_reviewer", gates_text)
        self.assertIn("qa_reviewer", gates_text)
        self.assertIn("planner", plan_skill_text)
        self.assertIn("qa_reviewer", plan_skill_text)
        self.assertIn("code_reviewer", review_skill_text)

        old_names = ["plan_critic", "test_designer", "pr_explorer"]
        for term in old_names:
            with self.subTest(legacy_term=term):
                self.assertNotIn(term, skill_text)
                self.assertNotIn(term, prompt_text)
                self.assertNotIn(term, codex_stack)
                self.assertNotIn(term, gates_text)

    def test_execution_templates_and_codex_app_docs_support_resume_and_handoff(self) -> None:
        expectations = {
            "docs/execution/templates/working-memory.md": [
                "Use this file as the live shared task snapshot.",
                "## Task Snapshot",
                "- Task ID:",
                "## Tier Entry Rationale",
                "## Gate Status",
                "## Milestone Continuation",
                "## Drift And Replan",
                "## Blockers And Waivers",
            ],
            "docs/execution/templates/plan.md": [
                "A fresh agent should be able to resume from the working tree and this plan alone.",
                "- Task ID:",
                "## Plan Acceptance Criteria",
                "## Research Triggers",
                "Research update rule:",
                "## Architecture And Control-Surface Triggers",
                "## ADR And Architecture Decision Record",
                "## Rollback, Reversibility, And Observability",
                "## Milestones And Review Loops",
                "## Codex App Routing",
            ],
            "docs/execution/templates/research-note.md": [
                "## Trigger And Question",
                "## Sources Checked",
                "## Findings",
                "## Plan Impact",
                "## ADR Impact",
            ],
            "docs/execution/templates/review-report.md": [
                "## Packet Context",
                "## Isolation And Review Mode",
                "## Findings",
                "## Acceptance Trace Review",
                "## Milestone Decision",
                "## Merge Or Completion Gate",
                "## Residual Risk And Waivers",
                "## Workflow Retro Signals",
            ],
            "docs/execution/templates/test-report.md": [
                "## Execution Context",
                "## Commands",
                "## Changed Surface And Test-Level Rationale",
                "## Behavior Matrix",
                "## Acceptance Criteria Trace",
                "## Rollback And Observability Checks",
                "## Coverage Gaps And Follow-Ups",
            ],
            "docs/execution/templates/release-rollout-note.md": [
                "## Rollback And Stop Conditions",
                "## Fallback And Compatibility",
                "## Open Risks",
            ],
            "docs/adr/ADR-template.md": [
                "## Decision Type",
                "## Owners",
                "## Date",
                "## Decision Record Discipline",
                "## Affected Surfaces",
                "## Rollout And Rollback",
                "## Observability And Stop Conditions",
                "## Compatibility And Migration",
            ],
        }

        for relative_path, expected_snippets in expectations.items():
            text = self.read_text(relative_path)
            for snippet in expected_snippets:
                with self.subTest(path=relative_path, snippet=snippet):
                    self.assertIn(snippet, text)

        execution_readme = self.read_text("docs/execution/README.md")
        codex_app_doc = self.read_text("docs/codex-app-workflow.md")
        self.assertIn("codex-app-workflow.md", execution_readme)
        self.assertIn("docs/execution/tasks/<task-id>/", execution_readme)
        self.assertIn("worktree-protocol.md", execution_readme)
        self.assertIn("workflow-enforcement.md", execution_readme)
        self.assertIn("research-note.md", execution_readme)
        self.assertIn("Gate 1 - Plan Acceptance", codex_app_doc)
        self.assertIn("Gate 6 - Merge And Completion", codex_app_doc)
        self.assertIn("implementation_worker", codex_app_doc)
        self.assertIn("workflow_steward", codex_app_doc)
        self.assertIn("Automation-on-Worktree", codex_app_doc)
        self.assertIn("What Each Surface Owns", codex_app_doc)
        self.assertIn("Helper Role Boundaries", codex_app_doc)
        self.assertIn("Migration And Compatibility", codex_app_doc)
        self.assertIn("Mixed Human Plus Agent Collaboration", codex_app_doc)
        self.assertIn("./scripts/workflow/setup-worktree.sh", codex_app_doc)
        self.assertIn("./scripts/workflow/preflight.sh", codex_app_doc)
        self.assertIn(".codex/hooks.json", codex_app_doc)
        self.assertIn("workflow-research-and-retro.md", codex_app_doc)
        self.assertIn("automation-recipes.md", codex_app_doc)

    def test_worktree_protocol_and_scripts_support_bootstrap_and_handoff(self) -> None:
        worktree_doc = self.read_text("docs/worktree-protocol.md")
        codex_readme = self.read_text(".codex/README.md")
        codex_app_doc = self.read_text("docs/codex-app-workflow.md")
        tasks_readme = self.read_text("docs/execution/tasks/README.md")

        for snippet in [
            "when a new worktree is required".title(),
            "Local versus Worktree versus Automation-on-Worktree",
            "codex/<task-id>",
            "docs/execution/tasks/<task-id>/",
            "./scripts/workflow/setup-worktree.sh",
            "./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate",
            "./scripts/workflow/validate-worktree.sh --task-id <task-id>",
            "./scripts/workflow/preflight.sh --task-id <task-id>",
            "one writer per branch",
            "one task packet per active non-trivial task",
            "detached HEAD",
            "Create branch here",
            ".gitignore",
            "top bar",
        ]:
            self.assertIn(snippet, worktree_doc)

        self.assertIn("./scripts/workflow/setup-worktree.sh", codex_readme)
        self.assertIn("./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate", codex_readme)
        self.assertIn("./scripts/workflow/init-task-packet.sh --task-id <task-id>", codex_readme)
        self.assertIn("./scripts/workflow/preflight.sh", codex_readme)
        self.assertIn("docs/execution/tasks/<task-id>/", tasks_readme)
        self.assertIn("./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate", tasks_readme)
        self.assertIn("./scripts/workflow/preflight.sh --task-id <task-id>", tasks_readme)
        self.assertIn("does not create `.botbrigade/`", codex_readme)
        self.assertIn("workflow guard treats as canonical on `codex/<task-id>` branches", tasks_readme)
        self.assertIn("without assuming repo-specific tests", worktree_doc)
        self.assertIn("reports a clean skip", worktree_doc)
        self.assertIn("does not require this source repo's workflow tests", codex_app_doc)
        self.assertIn("reports a clean skip", codex_app_doc)

        for relative_path in [
            "scripts/workflow/setup-worktree.sh",
            "scripts/workflow/init-task-packet.sh",
            "scripts/workflow/validate-worktree.sh",
            "scripts/workflow/preflight.sh",
            "scripts/workflow/audit-workflow.sh",
            "scripts/workflow/commit-check.sh",
            "scripts/workflow/ship-check.sh",
            "scripts/workflow/run-repo-tests.sh",
        ]:
            with self.subTest(script=relative_path):
                result = subprocess.run(
                    [str(self.root / relative_path), "--help"],
                    cwd=self.root,
                    check=True,
                    capture_output=True,
                    text=True,
                )
                self.assertIn("Usage:", result.stdout)

    def test_repo_lifecycle_docs_keep_repo_bootstrap_separate_from_task_packets_and_global_install(self) -> None:
        readme_text = self.read_text("README.md")
        agents_text = self.read_text("AGENTS.md")
        codex_readme = self.read_text(".codex/README.md")
        codex_app_doc = self.read_text("docs/codex-app-workflow.md")
        execution_readme = self.read_text("docs/execution/README.md")
        tasks_readme = self.read_text("docs/execution/tasks/README.md")
        worktree_doc = self.read_text("docs/worktree-protocol.md")
        enforcement_text = self.read_text("docs/workflow-enforcement.md")
        bridge_readme = self.read_text("package/codex-home/README.md")

        self.assertIn("Repo Kit Lifecycle", readme_text)
        self.assertIn("python3 scripts/package_manager.py init", readme_text)
        self.assertIn("python3 scripts/package_manager.py doctor", readme_text)
        self.assertIn("python3 scripts/package_manager.py upgrade", readme_text)
        self.assertIn("./scripts/workflow/init-task-packet.sh", readme_text)
        self.assertIn("Global Install Profiles", readme_text)

        self.assertIn("scripts/package_manager.py init|doctor|upgrade", agents_text)
        self.assertIn("./scripts/workflow/init-task-packet.sh", agents_text)
        self.assertIn("install --profile botbrigade-only", agents_text)

        self.assertIn("python3 scripts/package_manager.py doctor", codex_readme)
        self.assertIn("does not create a task packet", codex_readme)
        self.assertIn("./scripts/workflow/init-task-packet.sh", codex_readme)
        self.assertIn("trusted repo", codex_readme)

        self.assertIn("python3 scripts/package_manager.py init", codex_app_doc)
        self.assertIn("python3 scripts/package_manager.py doctor", codex_app_doc)
        self.assertIn("python3 scripts/package_manager.py upgrade", codex_app_doc)
        self.assertIn("install --profile botbrigade-only", codex_app_doc)
        self.assertIn("./scripts/workflow/init-task-packet.sh", codex_app_doc)

        self.assertIn("python3 scripts/package_manager.py init", execution_readme)
        self.assertIn("./scripts/workflow/init-task-packet.sh", execution_readme)
        self.assertIn("canonical active packet for `T1` and `T2`", execution_readme)

        self.assertIn("repo workflow kit lifecycle is separate", tasks_readme)
        self.assertIn("python3 scripts/package_manager.py doctor", tasks_readme)
        self.assertIn("./scripts/workflow/init-task-packet.sh", tasks_readme)

        self.assertIn("python3 scripts/package_manager.py init", worktree_doc)
        self.assertIn("python3 scripts/package_manager.py upgrade", worktree_doc)
        self.assertIn("./scripts/workflow/init-task-packet.sh", worktree_doc)

        self.assertIn("python3 scripts/package_manager.py doctor", enforcement_text)
        self.assertIn("does not replace `preflight.sh`", enforcement_text)

        self.assertIn("python3 scripts/package_manager.py install", bridge_readme)
        self.assertIn("python3 scripts/package_manager.py init|doctor|upgrade", bridge_readme)
        self.assertIn("repo workflow kit", bridge_readme)

    def test_branch_task_packet_takes_precedence_over_top_level_fallback(self) -> None:
        workflow_guard = self.load_workflow_guard()

        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)
            subprocess.run(
                ["git", "-C", str(repo_root), "checkout", "-b", "codex/demo-task"],
                check=True,
                capture_output=True,
                text=True,
            )

            top_level_packet = repo_root / "docs" / "execution"
            branch_packet = top_level_packet / "tasks" / "demo-task"
            top_level_packet.mkdir(parents=True, exist_ok=True)
            branch_packet.mkdir(parents=True, exist_ok=True)

            (top_level_packet / "working-memory.md").write_text(
                "- Tier: `T2`\n- Current gate: `Gate 6 - Merge And Completion`\n",
                encoding="utf-8",
            )
            (branch_packet / "working-memory.md").write_text(
                "- Tier: `T1`\n- Current gate: `Gate 4 - Execute Slice`\n",
                encoding="utf-8",
            )

            context = workflow_guard.build_context(repo_root, task_id=None, explicit_tier=None)

            self.assertEqual(context.task_id, "demo-task")
            self.assertEqual(context.packet_dir, branch_packet)
            self.assertEqual(context.packet_rel, "docs/execution/tasks/demo-task")
            self.assertEqual(context.tier, "T1")
            self.assertEqual(context.current_gate, "Gate 4 - Execute Slice")

    def test_codex_branch_selects_task_packet_even_before_packet_exists(self) -> None:
        workflow_guard = self.load_workflow_guard()

        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)
            subprocess.run(
                ["git", "-C", str(repo_root), "checkout", "-b", "codex/demo-task"],
                check=True,
                capture_output=True,
                text=True,
            )

            top_level_packet = repo_root / "docs" / "execution"
            top_level_packet.mkdir(parents=True, exist_ok=True)
            (top_level_packet / "working-memory.md").write_text(
                "- Tier: `T2`\n- Current gate: `Gate 6 - Merge And Completion`\n",
                encoding="utf-8",
            )

            context = workflow_guard.build_context(repo_root, task_id=None, explicit_tier=None)

            self.assertEqual(context.task_id, "demo-task")
            self.assertEqual(context.packet_dir, repo_root / "docs" / "execution" / "tasks" / "demo-task")
            self.assertEqual(context.packet_rel, "docs/execution/tasks/demo-task")
            self.assertFalse(context.packet_dir.exists())

    def test_setup_worktree_bootstraps_tracked_packet_root_without_botbrigade(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)

            for relative_path in [
                "AGENTS.md",
                ".codex/config.toml",
                ".codex/README.md",
                "docs/worktree-protocol.md",
                "docs/execution/tasks/README.md",
                "docs/execution/templates/working-memory.md",
                "docs/execution/templates/plan.md",
                "docs/execution/templates/research-note.md",
                "docs/execution/templates/review-report.md",
                "docs/execution/templates/test-report.md",
                "docs/execution/templates/backlog.md",
                "docs/execution/templates/release-rollout-note.md",
            ]:
                self.copy_file(relative_path, repo_root)

            shutil.copytree(self.root / "scripts" / "workflow", repo_root / "scripts" / "workflow")

            subprocess.run(
                ["./scripts/workflow/setup-worktree.sh"],
                cwd=repo_root,
                check=True,
                capture_output=True,
                text=True,
            )

            self.assertTrue((repo_root / "docs" / "execution" / "tasks").exists())
            self.assertFalse((repo_root / ".botbrigade").exists())

    def test_setup_worktree_can_bootstrap_and_validate_named_task_packet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)

            for relative_path in [
                "AGENTS.md",
                ".codex/config.toml",
                ".codex/README.md",
                "docs/worktree-protocol.md",
                "docs/execution/tasks/README.md",
                "docs/execution/templates/working-memory.md",
                "docs/execution/templates/plan.md",
                "docs/execution/templates/research-note.md",
                "docs/execution/templates/review-report.md",
                "docs/execution/templates/test-report.md",
                "docs/execution/templates/backlog.md",
                "docs/execution/templates/release-rollout-note.md",
            ]:
                self.copy_file(relative_path, repo_root)

            shutil.copytree(self.root / "scripts" / "workflow", repo_root / "scripts" / "workflow")

            result = subprocess.run(
                [
                    "./scripts/workflow/setup-worktree.sh",
                    "--task-id",
                    "demo-task",
                    "--tier",
                    "T1",
                    "--mode",
                    "worktree",
                    "--validate",
                ],
                cwd=repo_root,
                check=True,
                capture_output=True,
                text=True,
            )

            packet_dir = repo_root / "docs" / "execution" / "tasks" / "demo-task"
            self.assertTrue((packet_dir / "working-memory.md").exists())
            self.assertTrue((packet_dir / "plan.md").exists())
            self.assertIn("Suggested branch: codex/demo-task", result.stdout)
            self.assertIn("Suggested worktree path: ../worktrees/demo-task", result.stdout)
            self.assertIn("Workflow V2 validation: ok", result.stdout)

    def test_task_packet_bootstrap_creates_research_note_and_supports_preflight(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)
            subprocess.run(
                ["git", "-C", str(repo_root), "checkout", "-b", "codex/demo-task"],
                check=True,
                capture_output=True,
                text=True,
            )

            for relative_path in [
                "AGENTS.md",
                ".codex/config.toml",
                ".codex/README.md",
                "docs/worktree-protocol.md",
                "docs/execution/tasks/README.md",
                "docs/execution/templates/working-memory.md",
                "docs/execution/templates/plan.md",
                "docs/execution/templates/research-note.md",
                "docs/execution/templates/review-report.md",
                "docs/execution/templates/test-report.md",
                "docs/execution/templates/backlog.md",
                "docs/execution/templates/release-rollout-note.md",
            ]:
                self.copy_file(relative_path, repo_root)

            shutil.copytree(self.root / "scripts" / "workflow", repo_root / "scripts" / "workflow")

            subprocess.run(
                ["./scripts/workflow/init-task-packet.sh", "--task-id", "demo-task", "--tier", "T1", "--mode", "worktree"],
                cwd=repo_root,
                check=True,
                capture_output=True,
                text=True,
            )

            packet_dir = repo_root / "docs" / "execution" / "tasks" / "demo-task"
            self.assertTrue((packet_dir / "research-note.md").exists())

            subprocess.run(
                ["./scripts/workflow/validate-worktree.sh", "--task-id", "demo-task"],
                cwd=repo_root,
                check=True,
                capture_output=True,
                text=True,
            )

            (packet_dir / "working-memory.md").write_text(
                (
                    "# Working Memory\n\n"
                    "## Task Snapshot\n\n"
                    "- Task ID: `demo-task`\n"
                    "- Task: Demo task\n"
                    "- Tier: `T1`\n"
                    "- Owner: main Codex write lane\n"
                    "- Current gate: `Gate 1 - Plan Acceptance`\n"
                    "- Current milestone: ready packet\n"
                    "- Isolation mode: local\n"
                    "- Execution packet: `docs/execution/tasks/demo-task`\n"
                    "- Worktree or branch: `codex/demo-task`\n"
                    "- Last updated: `2026-04-03`\n\n"
                    "## Tier Entry Rationale\n\n"
                    "Verified:\n"
                    "- This is a real packet.\n\n"
                    "## Gate Status\n\n"
                    "| Gate | Status | Notes |\n"
                    "| --- | --- | --- |\n"
                    "| Classify | `passed` | ready |\n\n"
                    "## Current Milestone\n\n"
                    "Verified:\n"
                    "- The packet is ready.\n\n"
                    "## Milestone Continuation\n\n"
                    "- Continue building on this milestone: yes\n"
                    "- Why: the accepted proof path still fits the slice\n"
                    "- Required reopen before continuing: none\n\n"
                    "## Decisions\n\n"
                    "| Decision | Why | Status | ADR or Note |\n"
                    "| --- | --- | --- | --- |\n"
                    "| keep packet current | resumability matters | `accepted` | `docs/adr/ADR-0001.md` |\n\n"
                    "## Drift And Replan\n\n"
                    "- Current drift class: `none`\n"
                    "- Why this drift class fits: no scope or boundary changes were introduced\n"
                    "- Trigger: none\n"
                    "- Reopened gate: none\n"
                    "- Replan action: none\n\n"
                    "## Blockers And Waivers\n\n"
                    "Pending:\n"
                    "- Blocker:\n"
                    "  Impact: none\n"
                    "  Next action: none\n\n"
                    "## Next Steps\n\n"
                    "1. Keep going.\n"
                    "2. Validate.\n"
                    "3. Close.\n\n"
                    "## Resume Here\n\n"
                    "- Start with: packet\n"
                    "- Then check: plan\n"
                ),
                encoding="utf-8",
            )

            (packet_dir / "plan.md").write_text(
                (
                    "# Plan\n\n"
                    "## Objective\n\n"
                    "Verified:\n"
                    "- Demo objective.\n\n"
                    "## Tier And Entry Check\n\n"
                    "- Task ID: `demo-task`\n"
                    "- Selected tier: `T1`\n"
                    "- Why this tier: non-trivial\n"
                    "- Why a lower tier is not enough: shared workflow surface\n"
                    "- Owner: main Codex write lane\n"
                    "- Isolation expectation: one owner\n"
                    "- Execution packet: `docs/execution/tasks/demo-task`\n\n"
                    "## Accepted Execution Brief\n\n"
                    "Verified:\n"
                    "- Implement the accepted slice.\n\n"
                    "## Plan Acceptance Criteria\n\n"
                    "- Resumable from the working tree and this plan alone.\n\n"
                    "## Success Criteria\n\n"
                    "| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |\n"
                    "| --- | --- | --- | --- | --- |\n"
                    "| packet stays coherent | reports | stale packet is caught before the next slice | owner | `ready` |\n\n"
                    "## Constraints And Assumptions\n\n"
                    "Verified:\n"
                    "- Keep the packet current.\n\n"
                    "Inferred:\n"
                    "- none\n\n"
                    "## Non-Goals\n\n"
                    "- none\n\n"
                    "## Research Triggers\n\n"
                    "| Trigger category | Why it applies here | Source to check | Owner | Status |\n"
                    "| --- | --- | --- | --- | --- |\n"
                    "| framework or library selection | none | none | owner | `done` |\n\n"
                    "Research update rule:\n"
                    "- If research only confirms the current plan, summarize it here.\n\n"
                    "## Architecture And Control-Surface Triggers\n\n"
                    "- Architecture gate required: no\n"
                    "- Triggered by: none\n"
                    "- Stable boundaries or invariants: keep one owner in the write lane\n"
                    "- Rejected options worth recording: none\n"
                    "- Compatibility, migration, or control-surface constraints: keep the packet format stable\n\n"
                    "## ADR And Architecture Decision Record\n\n"
                    "- ADR required: no\n"
                    "- Why: none\n"
                    "- Path: `docs/adr/ADR-9000-demo.md`\n"
                    "- Status: `not-needed`\n"
                    "- Decision owner: workflow owner\n\n"
                    "## Rollback, Reversibility, And Observability\n\n"
                    "Verified:\n"
                    "- Rollback owner: workflow owner\n"
                    "- Rollback action: revert the slice\n"
                    "- Reversibility limits: no data migration in this demo packet\n"
                    "- Stop condition: hold if packet, tests, and review stop agreeing\n"
                    "- Observability signals to watch: packet freshness, review report, and test report\n"
                    "- Expected failure modes: stale packet or missing proof\n\n"
                    "## Affected Surfaces\n\n"
                    "- scripts\n\n"
                    "## Milestones And Review Loops\n\n"
                    "1. [x] First meaningful slice.\n"
                    "2. [ ] Prove and review the slice before continuing.\n"
                    "3. [ ] Reopen the plan or architecture gate if drift changes the slice.\n"
                    "4. [ ] Close the merge and completion gate.\n\n"
                    "Continuation rule:\n"
                    "- Do not continue until the packet, review notes, test notes, and drift decision are current.\n\n"
                    "## Codex App Routing\n\n"
                    "- Owner lane: main thread\n"
                    "- Recommended repo `.codex` helpers: `planner`\n"
                    "- Useful slash commands: `/plan`\n"
                    "- Suggested branch: `codex/demo-task`\n"
                    "- Suggested worktree: `../worktrees/demo-task`\n"
                    "- Handoff or resume note: start here\n\n"
                    "## Validation Strategy\n\n"
                    "- Use the repo checks.\n\n"
                    "## Docs, Rollout, And Deferred Impact\n\n"
                    "- Keep reports updated.\n\n"
                    "## Resume Guide\n\n"
                    "- Resume from the plan and working tree.\n"
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                ["./scripts/workflow/preflight.sh", "--task-id", "demo-task"],
                cwd=repo_root,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Result: passed", result.stdout)

    def test_repo_docs_make_repo_scoped_codex_primary_and_global_install_a_bridge(self) -> None:
        readme_text = self.read_text("README.md")
        design_text = self.read_text("docs/workflow-v2-design.md")
        skills_readme = self.read_text("skills/README.md")
        current_work_text = self.read_text("CURRENT_WORK.md")
        backlog_text = self.read_text("BACKLOG.md")
        enforcement_text = self.read_text("docs/workflow-enforcement.md")
        bridge_readme = self.read_text("package/codex-home/README.md")

        self.assertIn("Preferred In This Repo", readme_text)
        self.assertIn("Surface Status", readme_text)
        self.assertIn("docs/codex-app-workflow.md", readme_text)
        self.assertIn("docs/worktree-protocol.md", readme_text)
        self.assertIn("docs/workflow-enforcement.md", readme_text)
        self.assertIn("docs/workflow-research-and-retro.md", readme_text)
        self.assertIn("docs/automation-recipes.md", readme_text)
        self.assertIn("docs/workflow-dogfooding.md", readme_text)
        self.assertIn("scripts/workflow/setup-worktree.sh", readme_text)
        self.assertIn("scripts/workflow/preflight.sh", readme_text)
        self.assertIn("compatibility bridge", readme_text)
        self.assertIn("Two-Layer Model", readme_text)
        self.assertIn("portable global base", readme_text.lower())
        self.assertIn("package/codex-home/README.md", readme_text)
        self.assertIn(".codex/config.toml", readme_text)
        self.assertIn(".codex/hooks.json", readme_text)

        self.assertIn("Phase 3: Repo-scoped Codex integration", design_text)
        self.assertIn("Phase 4: Worktree and local-environment support", design_text)
        self.assertIn("Phase 5: Enforcement and drift control", design_text)
        self.assertIn("Phase 6: Research, automation, and self-improvement", design_text)
        self.assertIn("Phase 7: Install and compatibility redesign", design_text)
        self.assertNotIn("### Phase 4: Enforcement and drift control", design_text)
        self.assertIn("clean_slate_reviewer", design_text)
        self.assertIn("context_keeper", design_text)
        self.assertIn("docs/execution/tasks/*", design_text)
        self.assertIn("weekly workflow health audit", design_text)

        self.assertIn(".codex/config.toml", skills_readme)
        self.assertIn("compatibility bridge", skills_readme)
        self.assertIn("docs/execution/working-memory.md", current_work_text)
        self.assertIn("docs/execution/tasks/<task-id>/working-memory.md", current_work_text)
        self.assertIn("compatibility pointer", current_work_text)
        self.assertNotIn("## Tasks", current_work_text)
        self.assertIn("docs/execution/backlog.md", backlog_text)
        self.assertIn("WF-PLAN", enforcement_text)
        self.assertIn("./scripts/workflow/preflight.sh", enforcement_text)
        self.assertIn(".codex/hooks.json", enforcement_text)
        self.assertIn("Waiver ID: WF-", enforcement_text)
        self.assertIn("compatibility bridge", bridge_readme.lower())
        self.assertIn("portable global base", bridge_readme.lower())
        self.assertIn("repo workflow kit", bridge_readme)
        self.assertIn("Fresh full installs now source managed `~/.codex` files from this folder", bridge_readme)
        self.assertIn("Legacy helper names", bridge_readme)

    def test_automation_recipes_stay_aligned_with_workflow_contract(self) -> None:
        automation_text = self.read_text("docs/automation-recipes.md")

        for snippet in [
            "Manual First",
            "Manual Setup Checklist",
            "skills define the method",
            "| `Local` |",
            "| `Worktree` |",
            "| `Automation-on-Worktree` |",
            "Weekly workflow health audit",
            "ADR staleness audit",
            "Changelog and release hygiene audit",
            "Agent-instruction drift audit",
            "Template consistency audit",
            "docs/execution/tasks/<task-id>/",
            "preflight.sh",
            "ship-check.sh",
        ]:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, automation_text)

        expected_sections = {
            "Weekly workflow health audit": "Workflow health audit",
            "ADR staleness audit": "ADR staleness audit",
            "Changelog and release hygiene audit": "Release hygiene audit",
            "Agent-instruction drift audit": "Instruction drift audit",
            "Template consistency audit": "Template consistency audit",
        }
        for heading, suggested_name in expected_sections.items():
            with self.subTest(automation=heading):
                match = re.search(rf"### {re.escape(heading)}\n(?P<body>.*?)(?:\n### |\Z)", automation_text, re.DOTALL)
                self.assertIsNotNone(match)
                body = match.group("body")
                self.assertIn("- Goal:", body)
                self.assertIn(f"- Suggested automation name: `{suggested_name}`", body)
                self.assertIn("- Recommended mode:", body)
                self.assertIn("- Suggested cadence:", body)
                self.assertIn("- Expected output: findings only, no edits", body)
                self.assertIn("Do not edit files.", body)

    def test_research_and_retro_docs_keep_research_notes_optional_and_short(self) -> None:
        research_text = self.read_text("docs/workflow-research-and-retro.md")
        template_text = self.read_text("docs/execution/templates/research-note.md")
        plan_template_text = self.read_text("docs/execution/templates/plan.md")
        execution_readme = self.read_text("docs/execution/README.md")

        for snippet in [
            "Do not create a note just because research happened.",
            "skip the separate note",
            "Treat `research-note.md` as a short change log for the accepted plan",
            "whether steward follow-up is required",
        ]:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, research_text)

        for snippet in [
            "Keep this note short.",
            "Do not copy the whole plan or ADR into this file.",
            "If the research only confirms the current plan, summarize that confirmation in `plan.md` instead of creating extra noise here.",
        ]:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, template_text)

        self.assertIn("If research only confirms the current plan, summarize that here instead of creating extra noise.", plan_template_text)
        self.assertIn("skip it when research only confirms the existing plan and capture that in `plan.md` instead", execution_readme)

    def test_workflow_dogfooding_references_live_enforcement_evidence(self) -> None:
        dogfooding_text = self.read_text("docs/workflow-dogfooding.md")
        enforcement_text = self.read_text("tests/test_workflow_enforcement.py")

        for snippet in [
            "| `T0` trivial task |",
            "| `T1` normal multi-file task |",
            "| `T2` architecture-sensitive task |",
            "## How To Re-Run The Simulation",
            "python3 -m unittest tests.test_workflow_enforcement -v",
            "python3 -m unittest tests.test_workflow_integrity -v",
        ]:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, dogfooding_text)

        for test_name in [
            "test_preflight_is_light_for_t0_without_packet",
            "test_preflight_requires_task_packet_on_codex_branch",
            "test_preflight_uses_top_level_packet_as_compatibility_fallback_off_task_branch",
            "test_commit_warns_for_t1_behavior_change_without_test_report",
            "test_commit_blocks_for_t2_control_surface_change_without_adr",
            "test_ship_blocks_when_t2_closeout_artifacts_are_missing",
            "test_ship_passes_for_complete_t2_packet",
        ]:
            with self.subTest(test_name=test_name):
                self.assertIn(test_name, dogfooding_text)
                self.assertIn(f"def {test_name}", enforcement_text)

    def test_hooks_config_and_docs_support_progressive_enforcement(self) -> None:
        hooks = json.loads(self.read_text(".codex/hooks.json"))
        codex_readme = self.read_text(".codex/README.md")
        agents_text = self.read_text("AGENTS.md")

        self.assertIn("hooks", hooks)
        self.assertIn("UserPromptSubmit", hooks["hooks"])
        self.assertIn("PreToolUse", hooks["hooks"])
        self.assertIn("Stop", hooks["hooks"])

        pre_tool_command = hooks["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        stop_command = hooks["hooks"]["Stop"][0]["hooks"][0]["command"]
        self.assertIn("codex_hook.py", pre_tool_command)
        self.assertIn("pre-tool-use", pre_tool_command)
        self.assertIn("stop", stop_command)

        self.assertIn("./scripts/workflow/preflight.sh", codex_readme)
        self.assertIn("./scripts/workflow/commit-check.sh", codex_readme)
        self.assertIn("hooks.json", codex_readme)
        self.assertIn(".codex/hooks.json", agents_text)
        self.assertIn("docs/workflow-enforcement.md", agents_text)
        self.assertIn("docs/workflow-research-and-retro.md", agents_text)
        self.assertIn("docs/automation-recipes.md", codex_readme)

    def test_global_install_bridge_uses_canonical_workflow_v2_helpers(self) -> None:
        config_text = self.read_text("package/codex-home/config.workflow.toml")
        install_spec = json.loads(self.read_text("package/install-spec.json"))
        bridge_readme = self.read_text("package/codex-home/README.md")
        managed_links = {
            link["target"]: link["source"] for link in install_spec["managed_links"] if link["target"].startswith("~/.codex/")
        }

        self.assertIn("[agents.planner]", config_text)
        self.assertIn("[agents.clean_slate_reviewer]", config_text)
        self.assertIn("[agents.architecture_reviewer]", config_text)
        self.assertIn("[agents.implementation_worker]", config_text)
        self.assertIn("[agents.code_reviewer]", config_text)
        self.assertIn("[agents.qa_reviewer]", config_text)
        self.assertIn("[agents.docs_researcher]", config_text)
        self.assertIn("[agents.context_keeper]", config_text)
        self.assertIn("[agents.workflow_steward]", config_text)
        self.assertNotIn("[agents.plan_critic]", config_text)
        self.assertNotIn("[agents.test_designer]", config_text)
        self.assertNotIn("[agents.pr_explorer]", config_text)
        self.assertNotIn("[mcp_servers.sentry]", config_text)

        managed_tables = set(install_spec["config"]["managed_tables"])
        self.assertIn("agents.planner", managed_tables)
        self.assertIn("agents.clean_slate_reviewer", managed_tables)
        self.assertIn("agents.code_reviewer", managed_tables)
        self.assertIn("agents.context_keeper", managed_tables)
        self.assertIn("agents.workflow_steward", managed_tables)
        self.assertNotIn("agents.plan_critic", managed_tables)
        self.assertNotIn("agents.test_designer", managed_tables)
        self.assertNotIn("agents.pr_explorer", managed_tables)
        self.assertNotIn("mcp_servers.sentry", managed_tables)
        self.assertEqual(managed_links["~/.codex/AGENTS.md"], "package/codex-home/AGENTS.md")
        self.assertEqual(managed_links["~/.codex/agents/planner.toml"], "package/codex-home/agents/planner.toml")
        self.assertEqual(
            managed_links["~/.codex/agents/clean_slate_reviewer.toml"],
            "package/codex-home/agents/clean_slate_reviewer.toml",
        )
        self.assertEqual(
            managed_links["~/.codex/agents/architecture_reviewer.toml"],
            "package/codex-home/agents/architecture_reviewer.toml",
        )
        self.assertNotIn(".codex/agents/planner.toml", managed_links.values())
        self.assertIn("compatibility bridge", bridge_readme.lower())
        self.assertIn("portable global base", bridge_readme.lower())
        self.assertIn("repo workflow kit", bridge_readme)


if __name__ == "__main__":
    unittest.main()
