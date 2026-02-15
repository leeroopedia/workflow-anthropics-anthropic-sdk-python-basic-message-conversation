"""Response processing utilities.

Functions for extracting text content, usage statistics, and metadata
from Anthropic Message response objects.
"""

import logging
from typing import Optional

from anthropic.types import Message, TextBlock

logger = logging.getLogger(__name__)


def extract_text(message: Message) -> str:
    """Extract the concatenated text content from a Message response.

    Iterates through all content blocks and joins text from TextBlock items.
    Non-text blocks (e.g., ToolUseBlock) are skipped.

    Args:
        message: A Message response from the API.

    Returns:
        The concatenated text from all TextBlock content blocks.

    Example:
        >>> text = extract_text(message)
        >>> print(text)
        "Hello! How can I help you today?"
    """
    parts = []
    for block in message.content:
        if isinstance(block, TextBlock):
            parts.append(block.text)
    return "".join(parts)


def extract_usage(message: Message) -> dict:
    """Extract token usage statistics from a Message response.

    Args:
        message: A Message response from the API.

    Returns:
        Dict with keys: input_tokens, output_tokens, and optionally
        cache_creation_input_tokens and cache_read_input_tokens.

    Example:
        >>> usage = extract_usage(message)
        >>> print(f"Input: {usage['input_tokens']}, Output: {usage['output_tokens']}")
    """
    usage = {
        "input_tokens": message.usage.input_tokens,
        "output_tokens": message.usage.output_tokens,
    }

    cache_creation = getattr(message.usage, "cache_creation_input_tokens", None)
    cache_read = getattr(message.usage, "cache_read_input_tokens", None)

    if cache_creation is not None:
        usage["cache_creation_input_tokens"] = cache_creation
    if cache_read is not None:
        usage["cache_read_input_tokens"] = cache_read

    return usage


def get_stop_reason(message: Message) -> Optional[str]:
    """Get the reason the model stopped generating.

    Args:
        message: A Message response from the API.

    Returns:
        One of: "end_turn", "max_tokens", "stop_sequence", "tool_use", or None.
    """
    return message.stop_reason
