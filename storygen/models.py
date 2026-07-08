from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class StoryConfig:
    title: str
    genre: str
    premise: str
    chapters: int = 1000
    chapter_range: str | None = None
    provider: str = "mock"
    model: str = "mock"
    output: str = "output"
    arc_size: int = 50
    temperature: float = 0.8
    max_tokens: int = 4096
    endpoint: str | None = None


@dataclass
class Arc:
    index: int
    title: str
    start_chapter: int
    end_chapter: int
    summary: str
    image_prompt: str


@dataclass
class Chapter:
    index: int
    title: str
    content: str
    arc_index: int


@dataclass
class StoryState:
    title: str
    genre: str
    next_chapter: int = 1
    completed_chapters: list[int] = field(default_factory=list)
