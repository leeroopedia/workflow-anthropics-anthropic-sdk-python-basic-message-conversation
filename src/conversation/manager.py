"""Multi-turn conversation manager.

Maintains conversation history across multiple API calls, handling
message accumulation, assistant response formatting, and token tracking.
"""

import logging
from typing import Optional, Union

from anthropic import Anthropic
from anthropic.types import Message, MessageParam, ModelParam

from src.messaging.request import send_message
from src.messaging.response import extract_text, extract_usage

logger = logging.getLogger(__name__)


class ConversationManager:
    """Manages a multi-turn conversation with Claude.

    Maintains the full message history and provides methods for sending
    user messages and retrieving assistant responses. The API is stateless,
    so the full history is sent with each request.

    Args:
        client: An initialized Anthropic client.
        model: Model identifier to use for all turns.
        max_tokens: Maximum tokens per response.
        system: Optional system prompt applied to all turns.

    Example:
        >>> from src.client import create_client
        >>> client = create_client()
        >>> convo = ConversationManager(client, system="You are a helpful tutor.")
        >>> response = convo.send("What is Python?")
        >>> print(response)
        >>> follow_up = convo.send("How does it compare to JavaScript?")
        >>> print(follow_up)
    """

    def __init__(
        self,
        client: Anthropic,
        model: ModelParam = "claude-sonnet-4-20250514",
        max_tokens: int = 1024,
        system: Optional[Union[str, list]] = None,
    ) -> None:
        self._client = client
        self._model = model
        self._max_tokens = max_tokens
        self._system = system
        self._messages: list[MessageParam] = []
        self._total_input_tokens = 0
        self._total_output_tokens = 0

    @property
    def messages(self) -> list[MessageParam]:
        """The current conversation history."""
        return list(self._messages)

    @property
    def turn_count(self) -> int:
        """Number of completed conversation turns (user + assistant pairs)."""
        return len(self._messages) // 2

    @property
    def total_tokens(self) -> dict:
        """Cumulative token usage across all turns."""
        return {
            "input_tokens": self._total_input_tokens,
            "output_tokens": self._total_output_tokens,
            "total": self._total_input_tokens + self._total_output_tokens,
        }

    def send(self, user_message: str) -> str:
        """Send a user message and return the assistant's text response.

        Appends the user message to history, sends the full conversation
        to the API, appends the assistant response, and returns the text.

        Args:
            user_message: The user's input text.

        Returns:
            The assistant's text response.
        """
        self._messages.append({"role": "user", "content": user_message})

        logger.info("Turn %d: sending user message (%d chars)", self.turn_count + 1, len(user_message))

        response: Message = send_message(
            client=self._client,
            messages=self._messages,
            model=self._model,
            max_tokens=self._max_tokens,
            system=self._system,
        )

        # Append assistant response to history
        self._messages.append({"role": "assistant", "content": response.content})

        # Track token usage
        usage = extract_usage(response)
        self._total_input_tokens += usage["input_tokens"]
        self._total_output_tokens += usage["output_tokens"]

        text = extract_text(response)
        logger.info("Turn %d complete (response: %d chars)", self.turn_count, len(text))

        return text

    def reset(self) -> None:
        """Clear conversation history and token counters."""
        self._messages.clear()
        self._total_input_tokens = 0
        self._total_output_tokens = 0
        logger.info("Conversation reset")
