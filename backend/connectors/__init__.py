from .base import AIConnector
from .claude import ClaudeConnector
from .openai_connector import OpenAIConnector
from .ollama import OllamaConnector

CONNECTORS = {
    "claude": ClaudeConnector,
    "openai": OpenAIConnector,
    "ollama": OllamaConnector,
}


def get_connector(provider: str, **kwargs) -> AIConnector:
    """Factory: get an AI connector by provider name."""
    if provider not in CONNECTORS:
        available = ", ".join(CONNECTORS.keys())
        raise ValueError(f"Unknown provider '{provider}'. Available: {available}")
    return CONNECTORS[provider](**kwargs)
