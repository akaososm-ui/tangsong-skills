#!/usr/bin/env python3
"""Initialize a structured local workspace for tangsong-ai-skill-coach."""
import argparse
from datetime import date
from pathlib import Path
import re
from typing import Dict, Optional


def make_slug(topic: str, explicit_slug: Optional[str]) -> str:
    if explicit_slug:
        cleaned = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff_-]+", "-", explicit_slug.strip()).strip("-")
        if cleaned:
            return cleaned
    cleaned = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff_-]+", "-", topic.strip()).strip("-")
    return cleaned or "skill-practice"


def render_templates(topic: str, today: str) -> Dict[str, str]:
    return {
        "goal.md": (
            f"# 学习目标：{topic}\n\n"
            f"- 创建日期：{today}\n"
            "- 真实使用场景：（几个月后，你希望自己独立应付什么场合？）\n"
            "- 当时谁会在场：\n"
            "- 会拿到的原始材料：\n"
            "- 必须独立交出的成果：\n"
            "- 时间限制：\n"
            "- 允许使用的工具或资料：\n"
            "- 判断做得好不好的标准（不用 AI 也能验证）：\n"
        ),
        "first-try.md": (
            f"# 第一天摸底记录：{topic}\n\n"
            "> 提示：请原封不动保留第一次作答，后续复盘时和第 7 步无 AI 验收对比。\n\n"
            f"- 作答日期：{today}\n"
            "- 简化版摸底任务：\n"
            "- 我的提问：\n"
            "- 我的原始回答：\n"
            "- 当时把握程度（1-10 分及理由）：\n"
            "- 表现拆解：\n"
            "  1. 自己就能做到的：\n"
            "  2. 给了提示就能做到的（附最小提示）：\n"
            "  3. 给了提示仍卡住的（最先出错的一步）：\n"
        ),
        "sources.md": (
            f"# 精选一手资料：{topic}\n\n"
            "- 最先需要突破的卡点：\n"
            "- 业内真实叫法与搜索关键词：\n\n"
            "## 核对后的学习资料\n"
            "1. 讲得清楚的解释：\n"
            "2. 亲手干过这件事的人给出的一手实例：\n"
            "3. 按直觉做却没奏效的反常案例：\n"
        ),
        "mistakes.md": (
            f"# 错题本：{topic}\n\n"
            "> 重点记录“信心十足却错得离谱”的题，并标注几天后换场景重考的方向。\n\n"
            "## 记录模板\n"
            f"- 日期：{today}\n"
            "- 当时想做什么：\n"
            "- 实际说了/做了什么（原话）：\n"
            "- 漏掉了什么：\n"
            "- 当时把握程度：\n"
            "- 起作用的最小提示：\n"
            "- 下次换场景重考方向：\n"
            "- 重考结果（自己发现 / 需提示 / 又漏掉）：\n"
        ),
        "next.md": (
            f"# 明日 20 分钟练习：{topic}\n\n"
            "- 状态：待完成（若上一题未做完，先保持原样不堆积新作业）\n"
            "- 明日练习题：\n"
            "- 对应核对标准：\n"
        ),
    }


def init_space(topic: str, output_dir: Path, slug: Optional[str], force: bool) -> Path:
    folder_name = f"learn-{make_slug(topic, slug)}"
    target_dir = output_dir / folder_name
    templates = render_templates(topic, date.today().isoformat())

    if target_dir.exists() and not force:
        existing = [name for name in templates if (target_dir / name).exists()]
        if existing:
            raise FileExistsError(
                f"Target already contains learning records ({', '.join(existing)}). "
                "Use --force to overwrite."
            )

    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "practice").mkdir(parents=True, exist_ok=True)

    for filename, content in templates.items():
        file_path = target_dir / filename
        if file_path.exists() and not force:
            continue
        file_path.write_text(content, encoding="utf-8")

    return target_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize a learning workspace for tangsong-ai-skill-coach.")
    parser.add_argument("--topic", required=True, help="Skill or topic to practice.")
    parser.add_argument("--output-dir", default=".", help="Parent directory where learn-<slug>/ will be created.")
    parser.add_argument("--slug", default=None, help="Optional folder slug suffix.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing markdown templates if present.")
    args = parser.parse_args()

    target = init_space(args.topic, Path(args.output_dir).resolve(), args.slug, args.force)
    print(f"Initialized learning workspace: {target}")


if __name__ == "__main__":
    main()
