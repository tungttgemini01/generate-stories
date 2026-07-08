from __future__ import annotations

import json
import os
import urllib.request

from .base import Provider


class XAIProvider(Provider):
    def __init__(
        self,
        model: str,
        endpoint: str | None = None,
        api_key_env: str = "XAI_API_KEY",
    ) -> None:
        super().__init__(model=model)
        self.endpoint = endpoint or "https://api.x.ai/v1/responses"
        self.api_key_env = api_key_env

    def generate(
        self,
        prompt: str,
        system: str,
        temperature: float = 0.8,
        max_tokens: int = 4096,
    ) -> str:
        api_key = os.environ.get(self.api_key_env)
        if not api_key:
            raise RuntimeError(f"Missing {self.api_key_env}")

        payload = {
            "model": self.model,
            "instructions": system,
            "input": prompt,
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }
        request = urllib.request.Request(
            self.endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=120) as response:
            data = json.loads(response.read().decode("utf-8"))

        if "output_text" in data:
            return data["output_text"].strip()

        texts: list[str] = []
        for item in data.get("output", []):
            for content in item.get("content", []):
                text = content.get("text")
                if text:
                    texts.append(text)
        if not texts:
            raise RuntimeError(f"Provider returned no text: {data}")
        return "\n".join(texts).strip()
