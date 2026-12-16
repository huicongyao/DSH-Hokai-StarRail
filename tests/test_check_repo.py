"""Regression tests for the repository's deterministic guard."""

from __future__ import annotations

import importlib.util
import shutil
import sys
import tempfile
import unittest
from pathlib import Path


SOURCE_ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("check_repo", SOURCE_ROOT / "scripts" / "check_repo.py")
assert SPEC and SPEC.loader
CHECK_REPO = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = CHECK_REPO
SPEC.loader.exec_module(CHECK_REPO)

IGNORE = shutil.ignore_patterns(".git", "artifacts", "third_party", "__pycache__", ".ptc-repl-*")


class CheckRepoTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        shutil.copytree(SOURCE_ROOT, self.root, ignore=IGNORE)
        # Git does not track empty directories. A fresh CI checkout therefore
        # has no docs/iterations/active/ while a developer work tree may keep
        # one after its last plan is archived. Always reproduce the checkout
        # shape so a passing local suite cannot rely on that untracked state.
        active_dir = self.root / "docs" / "iterations" / "active"
        if active_dir.is_dir() and not any(active_dir.iterdir()):
            active_dir.rmdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def failed_checks(self) -> set[str]:
        return {name for name, issues in CHECK_REPO.run_checks(self.root) if issues}

    def test_current_repository_passes(self) -> None:
        failures = [(name, [i.message for i in issues]) for name, issues in CHECK_REPO.run_checks(self.root) if issues]
        self.assertEqual([], failures)

    def test_oversized_agent_entry_is_rejected(self) -> None:
        path = self.root / "AGENTS.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n" + "冗余说明\n" * 100, encoding="utf-8")
        self.assertIn("agent-map", self.failed_checks())

    def test_broken_relative_link_is_rejected(self) -> None:
        path = self.root / "docs" / "iteration.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n[坏链接](this-page-does-not-exist.md)\n", encoding="utf-8")
        self.assertIn("relative-links", self.failed_checks())

    def test_unmapped_document_is_rejected(self) -> None:
        path = self.root / "docs" / "game" / "orphan.md"
        path.write_text("# 新事实\n\n- 核验日期 / 适用版本 / 服务器范围 / 来源\n", encoding="utf-8")
        self.assertIn("docs-map", self.failed_checks())

    def test_multiple_active_iterations_are_rejected(self) -> None:
        active_dir = self.root / "docs" / "iterations" / "active"
        active_dir.mkdir(parents=True, exist_ok=True)
        for suffix in ("first", "second"):
            plan = "\n".join(
                [
                    "---",
                    "id: HSR-99" + ("8" if suffix == "first" else "9"),
                    "status: active",
                    "opened: 2026-12-16",
                    "closed:",
                    "---",
                    f"# {suffix} active plan",
                    "## 证据与假设",
                    "## 有界改动",
                    "## 验收与回滚",
                    "## 执行日志",
                    "",
                ]
            )
            (active_dir / f"2026-12-16-{suffix}.md").write_text(plan, encoding="utf-8")
        self.assertIn("iterations", self.failed_checks())

    def test_completed_plan_requires_result(self) -> None:
        completed = self.root / "docs" / "iterations" / "completed" / "2026-12-16-harness-bootstrap.md"
        text = completed.read_text(encoding="utf-8").split("## 结果", 1)[0]
        completed.write_text(text, encoding="utf-8")
        self.assertIn("iterations", self.failed_checks())

    def test_uid_value_is_rejected_without_echoing_it(self) -> None:
        # Assemble at runtime so even a fake standalone account-looking number
        # never appears in tracked text or gets copied as a real identifier.
        fake_uid = "12345" + "6789"
        path = self.root / "docs" / "game" / "overview.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nUID: " + fake_uid + "\n", encoding="utf-8")
        privacy_issues = [issue for name, issues in CHECK_REPO.run_checks(self.root) if name == "privacy" for issue in issues]
        self.assertTrue(privacy_issues)
        self.assertTrue(all(fake_uid not in issue.message for issue in privacy_issues))


if __name__ == "__main__":
    unittest.main()
