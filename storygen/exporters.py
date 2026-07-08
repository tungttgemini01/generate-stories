from __future__ import annotations

from pathlib import Path

from .models import Arc, Chapter, StoryConfig
from .utils import ensure_dir, sanitize_filename


def output_paths(config: StoryConfig) -> tuple[Path, Path]:
    base = sanitize_filename(config.title)
    output_dir = Path(config.output)
    return output_dir / f"{base}.arc-images.md", output_dir / f"{base}.chapters.md"


def write_arc_images(config: StoryConfig, story_description: str, arcs: list[Arc]) -> Path:
    path, _ = output_paths(config)
    ensure_dir(path.parent)
    lines = [f"# {config.title}", "", "## Mo Ta Truyen", "", story_description.strip(), "", "## Arcs"]
    for arc in arcs:
        lines.extend(
            [
                "",
                f"### Arc {arc.index}: {arc.title}",
                "",
                f"- Khoang chuong: {arc.start_chapter}-{arc.end_chapter}",
                f"- Mo ta: {arc.summary}",
                f"- Prompt tao anh: {arc.image_prompt}",
            ]
        )
    path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    return path


def write_chapters(config: StoryConfig, chapters: list[Chapter]) -> Path:
    _, path = output_paths(config)
    ensure_dir(path.parent)
    lines = [f"# {config.title}"]
    for chapter in sorted(chapters, key=lambda item: item.index):
        content = chapter.content.strip()
        if content.startswith("# Chuong"):
            content = content.replace("# Chuong", "## Chuong", 1)
            lines.extend(["", content])
        else:
            lines.extend(["", f"## Chuong {chapter.index}: {chapter.title}", "", content])
    path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    return path
