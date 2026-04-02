import os
from .base import AIConnector


class OpenAIConnector(AIConnector):
    """OpenAI GPT connector."""

    def __init__(self, api_key: str | None = None, model: str = "gpt-4o"):
        try:
            import openai
        except ImportError:
            raise ImportError("pip install openai")

        self._api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self._model = model
        self._client = openai.OpenAI(api_key=self._api_key)

    def send_message(self, messages: list[dict], system_prompt: str) -> str:
        full_messages = [{"role": "system", "content": system_prompt}] + messages
        response = self._client.chat.completions.create(
            model=self._model,
            max_tokens=512,
            messages=full_messages,
        )
        return response.choices[0].message.content

    @property
    def name(self) -> str:
        return "OpenAI"
