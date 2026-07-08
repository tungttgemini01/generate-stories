from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import StoryConfig


def load_config_file(path: str | None) -> dict[str, Any]:
    if not path:
        return {}
    config_path = Path(path)
    data = json.loads(config_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Config file must contain a JSON object")
    return data


def config_from_args(args: Any) -> StoryConfig:
    file_config = load_config_file(getattr(args, "config", None))
    values = {
        "title": args.title,
        "genre": args.genre,
        "premise": args.premise,
        "chapters": args.chapters,
        "chapter_range": args.chapter_range,
        "provider": args.provider,
        "model": args.model,
        "output": args.output,
        "arc_size": args.arc_size,
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
        "endpoint": args.endpoint,
    }
    merged = {**file_config, **{key: value for key, value in values.items() if value is not None}}
    missing = [key for key in ("title", "genre", "premise") if not merged.get(key)]
    if missing:
        raise ValueError(f"Missing required config values: {', '.join(missing)}")
    return StoryConfig(**merged)
