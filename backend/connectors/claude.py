import os
from .base import AIConnector


class ClaudeConnector(AIConnector):
    """Anthropic Claude connector."""

    def __init__(self, api_key: str | None = None, model: str = "claude-sonnet-4-6"):
        try:
            import anthropic
        except ImportError:
            raise ImportError("pip install anthropic")

        self._api_key = api_key or os.getenv("ANTHROPIC_API_KEY", "")
        self._model = model
        self._client = anthropic.Anthropic(api_key=self._api_key)

    def send_message(self, messages: list[dict], system_prompt: str) -> str:
        response = self._client.messages.create(
            model=self._model,
            max_tokens=512,
            system=system_prompt,
            messages=messages,
        )
        return response.content[0].text

    @property
    def name(self) -> str:
        return "Claude"
