from __future__ import annotations

import argparse

from .config import config_from_args
from .generator import generate_story


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="storygen")
    subparsers = parser.add_subparsers(dest="command", required=True)

    generate = subparsers.add_parser("generate", help="Generate or resume a long-form story")
    generate.add_argument("--config", help="JSON config file. CLI flags override file values.")
    generate.add_argument("--title")
    generate.add_argument("--genre")
    generate.add_argument("--premise")
    generate.add_argument("--chapters", type=int)
    generate.add_argument("--chapter-range")
    generate.add_argument("--provider", choices=["mock", "gemini", "xai", "opencode", "openai-compatible"])
    generate.add_argument("--model")
    generate.add_argument("--endpoint")
    generate.add_argument("--output")
    generate.add_argument("--arc-size", type=int)
    generate.add_argument("--temperature", type=float)
    generate.add_argument("--max-tokens", type=int)
    generate.add_argument("--limit", type=int, help="Generate only N chapters in this run")
    generate.add_argument("--overwrite", action="store_true")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "generate":
        config = config_from_args(args)
        result = generate_story(config, limit=args.limit, overwrite=args.overwrite)
        print(f"Arc/image file: {result['arc_file']}")
        print(f"Chapters file: {result['chapters_file']}")
