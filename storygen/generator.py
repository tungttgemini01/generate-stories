from __future__ import annotations

import math
import re
from dataclasses import asdict
from pathlib import Path

from .exporters import write_arc_images, write_chapters
from .models import Arc, Chapter, StoryConfig
from .prompts import arc_outline_prompt, chapter_prompt, story_bible_prompt, system_prompt
from .providers import create_provider
from .utils import ensure_dir, read_json, write_json


def parse_chapter_range(value: str | None, fallback: int) -> tuple[int, int]:
    if not value:
        return fallback, fallback
    match = re.fullmatch(r"\s*(\d+)\s*-\s*(\d+)\s*", value)
    if not match:
        raise ValueError("--chapter-range must look like 900-1100")
    start, end = int(match.group(1)), int(match.group(2))
    if start <= 0 or end < start:
        raise ValueError("--chapter-range must be positive and ascending")
    return start, end


def build_arcs(config: StoryConfig, raw_outline: str) -> list[Arc]:
    arc_count = max(1, math.ceil(config.chapters / config.arc_size))
    arcs: list[Arc] = []
    lines = [line.strip() for line in raw_outline.splitlines() if line.strip()]
    for index in range(1, arc_count + 1):
        start = ((index - 1) * config.arc_size) + 1
        end = min(index * config.arc_size, config.chapters)
        source = lines[index - 1] if index - 1 < len(lines) else ""
        parts = [part.strip() for part in source.split("|")]
        title = parts[0].removeprefix(f"Arc {index}:").strip() if parts else f"Arc {index}"
        summary = parts[2] if len(parts) > 2 else f"Arc {index} cua hanh trinh {config.title}."
        image_prompt = (
            parts[3]
            if len(parts) > 3
            else f"cinematic Chinese web novel scene for arc {index}, {config.genre}, dramatic lighting"
        )
        arcs.append(
            Arc(
                index=index,
                title=title or f"Arc {index}",
                start_chapter=start,
                end_chapter=end,
                summary=summary,
                image_prompt=image_prompt,
            )
        )
    return arcs


def load_existing_chapters(chapters_dir: Path) -> list[Chapter]:
    chapters: list[Chapter] = []
    for path in sorted(chapters_dir.glob("*.md")):
        match = re.fullmatch(r"(\d{4})\.md", path.name)
        if not match:
            continue
        index = int(match.group(1))
        content = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s*Chuong\s+\d+:\s*(.+)$", content, re.MULTILINE)
        chapters.append(
            Chapter(
                index=index,
                title=title_match.group(1).strip() if title_match else f"Chuong {index}",
                content=content,
                arc_index=0,
            )
        )
    return chapters


def find_arc(arcs: list[Arc], chapter_index: int) -> Arc:
    for arc in arcs:
        if arc.start_chapter <= chapter_index <= arc.end_chapter:
            return arc
    return arcs[-1]


def generate_story(config: StoryConfig, limit: int | None = None, overwrite: bool = False) -> dict[str, str]:
    parse_chapter_range(config.chapter_range, config.chapters)
    output_dir = Path(config.output)
    chapters_dir = output_dir / "chapters"
    ensure_dir(chapters_dir)

    provider = create_provider(config.provider, config.model, endpoint=config.endpoint)
    system = system_prompt(config)

    state_path = output_dir / "state.json"
    memory_path = output_dir / "memory.json"
    outlines_path = output_dir / "outlines.json"

    if overwrite:
        state = {"next_chapter": 1, "completed_chapters": []}
        memory = {"summary": ""}
    else:
        state = read_json(state_path, {"next_chapter": 1, "completed_chapters": []})
        memory = read_json(memory_path, {"summary": ""})

    story_bible = provider.generate(
        story_bible_prompt(config),
        system=system,
        temperature=config.temperature,
        max_tokens=config.max_tokens,
    )
    arc_count = max(1, math.ceil(config.chapters / config.arc_size))
    raw_outline = provider.generate(
        arc_outline_prompt(config, arc_count),
        system=system,
        temperature=config.temperature,
        max_tokens=config.max_tokens,
    )
    arcs = build_arcs(config, raw_outline)
    write_json(outlines_path, {"story_bible": story_bible, "arcs": [asdict(arc) for arc in arcs]})

    completed = set(state.get("completed_chapters", []))
    start_chapter = 1 if overwrite else int(state.get("next_chapter", 1))
    end_chapter = config.chapters if limit is None else min(config.chapters, start_chapter + limit - 1)

    for chapter_index in range(start_chapter, end_chapter + 1):
        chapter_file = chapters_dir / f"{chapter_index:04d}.md"
        if chapter_index in completed and chapter_file.exists() and not overwrite:
            continue

        arc = find_arc(arcs, chapter_index)
        content = provider.generate(
            chapter_prompt(config, arc, chapter_index, memory.get("summary", "")),
            system=system,
            temperature=config.temperature,
            max_tokens=config.max_tokens,
        )
        chapter_file.write_text(content.strip() + "\n", encoding="utf-8")
        completed.add(chapter_index)
        memory["summary"] = (
            memory.get("summary", "")
            + f"\n- Chuong {chapter_index}: da xay ra su kien chinh trong {arc.title}."
        ).strip()
        state = {"next_chapter": chapter_index + 1, "completed_chapters": sorted(completed)}
        write_json(memory_path, memory)
        write_json(state_path, state)

    chapters = load_existing_chapters(chapters_dir)
    arc_file = write_arc_images(config, story_bible, arcs)
    chapters_file = write_chapters(config, chapters)
    return {"arc_file": str(arc_file), "chapters_file": str(chapters_file)}
