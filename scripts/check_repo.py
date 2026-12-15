#!/usr/bin/env python3
"""Deterministic repository guard for the Star Rail assistant project.

This checks *engineering artifacts* (maps, links, privacy, work state), not game
behavior. A passing run is necessary, never sufficient, for claiming a game
automation works.

Usage:
    python scripts/check_repo.py [--root PATH]

Exit code 0 means every check passed; 1 means at least one drift was found.
Only Python's standard library is used.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote


REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/README.md",
    "docs/architecture.md",
    "docs/iteration.md",
    "docs/backlog.md",
    "docs/iterations/README.md",
    "docs/iterations/_template.md",
    "docs/game/overview.md",
    "docs/game/daily-baseline.md",
    "docs/playbooks/daily.md",
    "scripts/check_repo.py",
    "tests/test_check_repo.py",
    ".githooks/pre-commit",
    ".github/workflows/repo-guard.yml",
)

AGENT_MAX_LINES = 100
AGENT_REQUIRED_ROUTES = (
    "docs/README.md",
    "docs/architecture.md",
    "docs/iteration.md",
    "docs/backlog.md",
    "docs/playbooks/daily.md",
)
README_REQUIRED_ROUTES = (
    "AGENTS.md",
    "docs/README.md",
    "docs/architecture.md",
    "docs/iteration.md",
    "docs/backlog.md",
    "docs/playbooks/daily.md",
)
TERMINAL_PLAN_STATUSES = {"done", "reverted", "stopped"}
REQUIRED_PLAN_SECTIONS = (
    "## 证据与假设",
    "## 有界改动",
    "## 验收与回滚",
    "## 执行日志",
)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^HSR-\d{3,}$")

# Deliberately format-based, not a list of private values. Do not put actual
# account identifiers or nicknames into this tracked file.
UID_VALUE_RE = re.compile(r"\bUID\b\s*(?:[:：=]|是|为)?\s*[0-9]{5,}", re.IGNORECASE)
TEXT_SUFFIXES = {".md", ".py", ".ps1", ".sh", ".yml", ".yaml", ".toml"}


@dataclass(frozen=True)
class Issue:
    check: str
    message: str
    fix: str


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _self_written_files(root: Path, suffixes: set[str] | None = None) -> list[Path]:
    """Return self-written project files, excluding generated/vendored/raw data."""
    excluded_dirs = {".git", "artifacts", "third_party", "node_modules", "__pycache__"}
    result: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in excluded_dirs for part in rel.parts):
            continue
        if suffixes is not None and path.suffix.lower() not in suffixes:
            continue
        result.append(path)
    return sorted(result)


def _rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _is_under(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def check_required_files(root: Path) -> list[Issue]:
    return [
        Issue(
            "required-files",
            f"缺少必需入口/工件：{rel}",
            "从仓库历史恢复该文件；若架构调整，请先更新检查器与文档地图，再移除入口。",
        )
        for rel in REQUIRED_FILES
        if not (root / rel).is_file()
    ]


def check_agent_map(root: Path) -> list[Issue]:
    path = root / "AGENTS.md"
    if not path.is_file():
        return []
    issues: list[Issue] = []
    text = _read(path)
    lines = len(text.splitlines())
    if lines > AGENT_MAX_LINES:
        issues.append(
            Issue(
                "agent-map",
                f"AGENTS.md 有 {lines} 行，超过 {AGENT_MAX_LINES} 行上限；根入口在变成手册。",
                "把稳定事实移到 docs/game/，执行步骤移到 docs/playbooks/，"
                "在根文件只保留红线、路由和最少协议，并更新 docs/README.md。",
            )
        )
    for route in AGENT_REQUIRED_ROUTES:
        if route not in text:
            issues.append(
                Issue(
                    "agent-map",
                    f"AGENTS.md 缺少通往 {route} 的路由。",
                    "在信息归属表中恢复该入口；新上下文不能靠猜路径找到权威文档。",
                )
            )
    return issues


def check_readme_routes(root: Path) -> list[Issue]:
    path = root / "README.md"
    if not path.is_file():
        return []
    text = _read(path)
    return [
        Issue(
            "readme-routes",
            f"README.md 缺少通往 {route} 的链接。",
            "恢复人类入口到核心地图/架构/迭代/路线的链接；不要只手写一份会腐烂的目录树。",
        )
        for route in README_REQUIRED_ROUTES
        if route not in text
    ]


def _relative_links(md_path: Path, text: str) -> list[str]:
    # Markdown images and inline links; ignore fenced code by stripping blocks.
    no_fences = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    targets: list[str] = []
    for match in re.finditer(r"!?\[[^\]]*\]\(([^)\n]+)\)", no_fences):
        raw = match.group(1).strip()
        if raw.startswith("<") and ">" in raw:
            target = raw[1 : raw.index(">")].strip()
        else:
            target = raw.split()[0] if raw.split() else ""
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target or re.match(r"^[A-Za-z]:[\\/]", target):
            continue
        targets.append(unquote(target).replace("\\", "/"))
    return targets


def check_relative_links(root: Path) -> list[Issue]:
    issues: list[Issue] = []
    md_files = [
        root / "AGENTS.md",
        root / "README.md",
    ] + _self_written_files(root, {".md"})
    seen: set[Path] = set()
    artifacts = root / "artifacts"
    for md in md_files:
        md = md.resolve()
        if md in seen or not md.is_file() or not _is_under(md, root):
            continue
        seen.add(md)
        for target in _relative_links(md, _read(md)):
            resolved = (md.parent / target).resolve()
            if _is_under(resolved, artifacts):
                # Raw evidence is intentionally untracked; links are local-only.
                continue
            if not resolved.exists():
                issues.append(
                    Issue(
                        "relative-links",
                        f"{md.relative_to(root.resolve()).as_posix()} → 缺失的相对链接 {target}",
                        "修正路径或恢复目标；若目标是私有/生成物，改为说明其本地位置而不是伪装成可点链接。"
                        "随后运行 python scripts/check_repo.py。",
                    )
                )
    return issues


def check_docs_map(root: Path) -> list[Issue]:
    docs = root / "docs"
    map_path = docs / "README.md"
    if not map_path.is_file():
        return []
    issues: list[Issue] = []
    linked: set[Path] = set()
    for target in _relative_links(map_path, _read(map_path)):
        linked.add((map_path.parent / target).resolve())
    for md in sorted(docs.rglob("*.md")):
        if md.resolve() == map_path.resolve():
            continue
        if md.resolve() not in linked:
            rel = _rel(md, root)
            issues.append(
                Issue(
                    "docs-map",
                    f"docs/README.md 没有收录 {rel}；地图漏项会让新上下文找不到文档。",
                    f"把 {rel} 加入 docs/README.md 的合适目录分组，并考虑加到一条任务阅读路线。",
                )
            )
    return issues


def check_experience_names(root: Path) -> list[Issue]:
    exp = root / "docs" / "experience"
    if not exp.is_dir():
        return []
    issues: list[Issue] = []
    for md in sorted(exp.glob("*.md")):
        if not re.match(r"^\d{4}-\d{2}-\d{2}-.+\.md$", md.name):
            issues.append(
                Issue(
                    "experience-names",
                    f"经验文件命名不符合 YYYY-MM-DD-topic.md：docs/experience/{md.name}",
                    "使用游戏观察/记录日期重命名，并更新 docs/README.md 及引用。",
                )
            )
        if not _read(md).lstrip().startswith("# "):
            issues.append(
                Issue(
                    "experience-names",
                    f"经验文件缺少一级标题：docs/experience/{md.name}",
                    "以日期、环境/版本、证据位置和实际观察组织一手记录。",
                )
            )
    return issues


def check_stable_fact_headers(root: Path) -> list[Issue]:
    issues: list[Issue] = []
    game_dir = root / "docs" / "game"
    if not game_dir.is_dir():
        return issues
    for md in sorted(game_dir.glob("*.md")):
        text = _read(md)
        for field in ("核验日期", "适用版本", "服务器范围", "来源"):
            if field not in text:
                issues.append(
                    Issue(
                        "fact-headers",
                        f"{_rel(md, root)} 缺少稳定事实元信息：{field}",
                        "在文首写清核验日期/适用版本/服务器范围/来源；单次观察放 docs/experience/。",
                    )
                )
    return issues


def check_playbooks(root: Path) -> list[Issue]:
    issues: list[Issue] = []
    pb_dir = root / "docs" / "playbooks"
    if not pb_dir.is_dir():
        return issues
    for md in sorted(pb_dir.glob("*.md")):
        text = _read(md)
        for field in ("验证状态", "依据", "失败处理"):
            if field not in text:
                issues.append(
                    Issue(
                        "playbooks",
                        f"{_rel(md, root)} 缺少 playbook 必需元素：{field}",
                        "写清验证状态与来源、执行前置/步骤/成功证据以及失败停止/恢复；未验证路线不要放这里。",
                    )
                )
    return issues


def _parse_front_matter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    result: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return result
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip("'\"")
    return {}


def check_iterations(root: Path) -> list[Issue]:
    base = root / "docs" / "iterations"
    issues: list[Issue] = []
    if not base.is_dir():
        return issues
    active_files: list[Path] = []
    ids: dict[str, str] = {}
    for area, expected in (("active", {"active"}), ("completed", TERMINAL_PLAN_STATUSES)):
        folder = base / area
        if not folder.is_dir():
            continue
        for plan in sorted(folder.glob("*.md")):
            rel = _rel(plan, root)
            if area == "active":
                active_files.append(plan)
            text = _read(plan)
            meta = _parse_front_matter(text)
            if not meta:
                issues.append(Issue("iterations", f"{rel} 缺少 --- front matter。", "从 docs/iterations/_template.md 复制元信息与章节。"))
                continue
            plan_id = meta.get("id", "")
            if not ID_RE.match(plan_id):
                issues.append(Issue("iterations", f"{rel} 的 id 无效：{plan_id!r}", "使用 HSR-000 形式的稳定 ID。"))
            elif plan_id in ids:
                issues.append(Issue("iterations", f"{rel} 复用 ID {plan_id}，已在 {ids[plan_id]} 使用。", "每个计划使用唯一 ID；不要覆盖旧账。"))
            else:
                ids[plan_id] = rel
            if meta.get("status") not in expected:
                issues.append(
                    Issue(
                        "iterations",
                        f"{rel} 的 status={meta.get('status')!r} 与所在目录 {area} 不一致。",
                        f"active 只能 status: active；completed 只能是 {sorted(TERMINAL_PLAN_STATUSES)} 之一。"
                        "完成后移动到 completed 并补 closed 日期与结果。",
                    )
                )
            for date_key in ("opened", "closed") if area == "completed" else ("opened",):
                if not DATE_RE.match(meta.get(date_key, "")):
                    issues.append(Issue("iterations", f"{rel} 的 {date_key} 不是 YYYY-MM-DD。", "填写真实开/关日期；未关闭的 active 可留空 closed。"))
            for heading in REQUIRED_PLAN_SECTIONS:
                if heading not in text:
                    issues.append(Issue("iterations", f"{rel} 缺少章节：{heading}", "使用 _template.md；先写可证伪预测与验收/回滚，再执行。"))
            if area == "completed" and "## 结果" not in text:
                issues.append(Issue("iterations", f"{rel} 已归档却缺少“## 结果”。", "补结论、实际变化和未解决风险；失败/回退也要留下结果。"))
    if len(active_files) > 1:
        names = ", ".join(_rel(p, root) for p in active_files)
        issues.append(
            Issue(
                "iterations",
                f"同时存在 {len(active_files)} 份 active 计划：{names}",
                "一次只保留一项在飞工作；继续其中一项，其余移回候选池或 completed（写清实际状态）。",
            )
        )
    return issues


def check_privacy(root: Path) -> list[Issue]:
    issues: list[Issue] = []
    for path in _self_written_files(root, TEXT_SUFFIXES):
        rel = _rel(path, root)
        try:
            text = _read(path)
        except UnicodeDecodeError:
            issues.append(Issue("privacy", f"{rel} 不是 UTF-8 文本。", "自写源码/文档使用 UTF-8；二进制证据放本地 artifacts/。"))
            continue
        match = UID_VALUE_RE.search(text)
        if match:
            # Do not echo the matched account identifier into terminal/CI logs.
            line_no = text[: match.start()].count("\n") + 1
            issues.append(
                Issue(
                    "privacy",
                    f"{rel}:{line_no} 疑似写入带具体数值的 UID。",
                    "从跟踪文本/提交历史中移除账号标识；原始截图放本地 artifacts/，正文只写脱敏规则。",
                )
            )
    # If this is a work tree, raw artifacts must never be tracked.
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=False,
            capture_output=True,
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        proc = None
    if proc is not None and proc.returncode == 0:
        for raw in proc.stdout.decode("utf-8", "replace").split("\0"):
            rel_posix = raw.replace("\\", "/")
            if rel_posix.startswith("artifacts/") or Path(rel_posix).name.startswith(".env"):
                issues.append(
                    Issue(
                        "privacy",
                        f"Git 跟踪了不应入库的原始/环境文件：{rel_posix}",
                        "git rm --cached 该文件并保留本地；若历史提交已含敏感信息，按仓库政策清除历史后再分享。",
                    )
                )
    return issues


CHECKS = (
    ("required-files", check_required_files),
    ("agent-map", check_agent_map),
    ("readme-routes", check_readme_routes),
    ("relative-links", check_relative_links),
    ("docs-map", check_docs_map),
    ("experience-names", check_experience_names),
    ("fact-headers", check_stable_fact_headers),
    ("playbooks", check_playbooks),
    ("iterations", check_iterations),
    ("privacy", check_privacy),
)


def run_checks(root: Path) -> list[tuple[str, list[Issue]]]:
    return [(name, check(root)) for name, check in CHECKS]


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        print(f"ERROR root is not a directory: {root}")
        return 1

    results = run_checks(root)
    failed = 0
    for name, issues in results:
        if not issues:
            print(f"PASS  {name}")
            continue
        failed += 1
        print(f"FAIL  {name}")
        for issue in issues:
            print(f"  - {issue.message}")
            print(f"    Fix: {issue.fix}")
    print(f"\nSummary: {len(results) - failed} checks passed, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
