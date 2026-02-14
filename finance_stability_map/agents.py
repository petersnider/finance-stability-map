"""Agent abstractions for the prototype."""

from .providers.openai_provider import OpenAIProvider


class NarrativeAgent:
    """Produces narrative summaries from generated reports."""

    def __init__(self, provider: OpenAIProvider | None = None) -> None:
        self.provider = provider or OpenAIProvider()

    def create_summary(self, report_text: str) -> str:
        return self.provider.summarize(report_text)
