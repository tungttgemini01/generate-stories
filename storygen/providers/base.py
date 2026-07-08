from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Provider:
    model: str

    def generate(
        self,
        prompt: str,
        system: str,
        temperature: float = 0.8,
        max_tokens: int = 4096,
    ) -> str:
        raise NotImplementedError
