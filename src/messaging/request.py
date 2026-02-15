"""Message request construction and execution.

Builds and sends message creation requests to the Anthropic Messages API,
handling parameter construction, API communication, and typed response parsing.
"""

import logging
from typing import Iterable, Optional, Union

from anthropic import Anthropic
from anthropic.types import Message, MessageParam, ModelParam

logger = logging.getLogger(__name__)


def send_message(
    client: Anthropic,
    messages: Iterable[MessageParam],
    model: ModelParam = "claude-sonnet-4-20250514",
    max_tokens: int = 1024,
    system: Optional[Union[str, list]] = None,
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    top_k: Optional[int] = None,
    stop_sequences: Optional[list[str]] = None,
) -> Message:
    """Send a message request to the Anthropic Messages API.

    Constructs the request payload from the provided parameters and executes
    it against the API. All optional parameters are omitted from the request
    when set to None, allowing the API to use its defaults.

    Args:
        client: An initialized Anthropic client.
        messages: Conversation history as a list of MessageParam dicts.
        model: Model identifier (e.g., "claude-sonnet-4-20250514").
        max_tokens: Maximum number of tokens to generate.
        system: Optional system prompt (string or list of content blocks).
        temperature: Sampling temperature (0.0 to 1.0).
        top_p: Nucleus sampling parameter.
        top_k: Top-k sampling parameter.
        stop_sequences: List of sequences that stop generation.

    Returns:
        A Message object containing the model's response.

    Raises:
        anthropic.APIError: On API communication failures.
        anthropic.BadRequestError: On invalid request parameters.

    Example:
        >>> message = send_message(
        ...     client,
        ...     messages=[{"role": "user", "content": "Hello!"}],
        ... )
        >>> print(message.content[0].text)
    """
    # Build kwargs, omitting None values so the API uses its defaults
    kwargs: dict = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": list(messages),
    }

    if system is not None:
        kwargs["system"] = system
    if temperature is not None:
        kwargs["temperature"] = temperature
    if top_p is not None:
        kwargs["top_p"] = top_p
    if top_k is not None:
        kwargs["top_k"] = top_k
    if stop_sequences is not None:
        kwargs["stop_sequences"] = stop_sequences

    logger.info("Sending message request (model=%s, max_tokens=%d, messages=%d)", model, max_tokens, len(kwargs["messages"]))
    logger.debug("Request kwargs: %s", {k: v for k, v in kwargs.items() if k != "messages"})

    response: Message = client.messages.create(**kwargs)

    logger.info(
        "Received response (id=%s, stop_reason=%s, input_tokens=%d, output_tokens=%d)",
        response.id,
        response.stop_reason,
        response.usage.input_tokens,
        response.usage.output_tokens,
    )

    return response
