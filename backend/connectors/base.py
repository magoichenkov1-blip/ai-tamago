from abc import ABC, abstractmethod


class AIConnector(ABC):
    """Abstract base class for AI provider connectors."""

    @abstractmethod
    def send_message(self, messages: list[dict], system_prompt: str) -> str:
        """Send a conversation to the AI and return the response text.

        Args:
            messages: List of {"role": "user"|"assistant", "content": "..."} dicts.
            system_prompt: System-level instructions for the AI.

        Returns:
            The AI's response as a string.
        """
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable provider name."""
        pass
