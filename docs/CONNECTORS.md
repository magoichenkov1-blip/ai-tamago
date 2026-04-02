# AI Connectors Guide

## How Connectors Work

AI Tamago uses a simple plugin architecture for AI providers. Each connector wraps a different LLM API behind a common interface.

## Using a Connector

Set `AI_PROVIDER` in your `.env` file:

```bash
AI_PROVIDER=claude    # Anthropic Claude
AI_PROVIDER=openai    # OpenAI GPT
AI_PROVIDER=ollama    # Local Ollama
```

## Available Connectors

### Claude (Anthropic)

```bash
AI_PROVIDER=claude
ANTHROPIC_API_KEY=sk-ant-...
```

Uses `claude-sonnet-4-6` by default. Best for personality and nuanced conversations.

### OpenAI (GPT)

```bash
AI_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

Uses `gpt-4o` by default. Fast and versatile.

### Ollama (Local)

```bash
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3
```

Free and private. Requires [Ollama](https://ollama.ai) installed locally.

## Adding a New Connector

1. Create a file in `backend/connectors/`, e.g. `gemini.py`:

```python
import os
from .base import AIConnector


class GeminiConnector(AIConnector):
    def __init__(self, api_key: str | None = None):
        self._api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        # Initialize your client here

    def send_message(self, messages: list[dict], system_prompt: str) -> str:
        # Convert messages to provider format
        # Call the API
        # Return response text
        return "Hello from Gemini!"

    @property
    def name(self) -> str:
        return "Gemini"
```

2. Register it in `backend/connectors/__init__.py`:

```python
from .gemini import GeminiConnector

CONNECTORS = {
    # ... existing connectors
    "gemini": GeminiConnector,
}
```

3. Add env variables to `.env.example`:

```bash
GEMINI_API_KEY=your-key-here
```

That's it. The factory function handles the rest.
