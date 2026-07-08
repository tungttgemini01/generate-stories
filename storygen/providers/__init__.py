from __future__ import annotations

from .base import Provider
from .gemini import GeminiProvider
from .mock import MockProvider
from .xai import XAIProvider


def create_provider(name: str, model: str, endpoint: str | None = None) -> Provider:
    normalized = name.lower()
    if normalized == "mock":
        return MockProvider(model=model)
    if normalized == "gemini":
        return GeminiProvider(model=model)
    if normalized == "xai":
        return XAIProvider(model=model, endpoint=endpoint)
    if normalized in {"opencode", "openai-compatible"}:
        return XAIProvider(model=model, endpoint=endpoint, api_key_env="OPENCODE_API_KEY")
    raise ValueError(f"Unsupported provider: {name}")
