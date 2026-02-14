"""OpenAI provider placeholder for future LLM-assisted analysis."""

from dataclasses import dataclass


@dataclass
class OpenAIProvider:
    """Simple stub provider that can be expanded later."""

    model: str = "gpt-4.1-mini"

    def summarize(self, text: str) -> str:
        """Return a deterministic placeholder summary."""

        return f"[{self.model}] Summary unavailable in prototype mode. Input length={len(text)}"
