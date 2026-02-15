"""Factory functions for creating Anthropic SDK clients.

Handles client initialization with authentication, retry policies,
and timeout configuration. Supports both synchronous and asynchronous clients.
"""

import logging
from typing import Optional

from anthropic import Anthropic, AsyncAnthropic

logger = logging.getLogger(__name__)


def create_client(
    api_key: Optional[str] = None,
    max_retries: int = 2,
    timeout: float = 600.0,
) -> Anthropic:
    """Create a synchronous Anthropic client.

    Args:
        api_key: Anthropic API key. If None, reads from ANTHROPIC_API_KEY env var.
        max_retries: Maximum number of retries for failed requests.
        timeout: Request timeout in seconds.

    Returns:
        Configured Anthropic client instance.

    Raises:
        anthropic.AuthenticationError: If no valid API key is found.

    Example:
        >>> client = create_client()
        >>> client = create_client(api_key="sk-ant-...", max_retries=3)
    """
    logger.info("Initializing Anthropic client (max_retries=%d, timeout=%.0fs)", max_retries, timeout)

    client = Anthropic(
        api_key=api_key,
        max_retries=max_retries,
        timeout=timeout,
    )

    logger.debug("Client initialized with base URL: %s", client.base_url)
    return client


def create_async_client(
    api_key: Optional[str] = None,
    max_retries: int = 2,
    timeout: float = 600.0,
) -> AsyncAnthropic:
    """Create an asynchronous Anthropic client.

    Args:
        api_key: Anthropic API key. If None, reads from ANTHROPIC_API_KEY env var.
        max_retries: Maximum number of retries for failed requests.
        timeout: Request timeout in seconds.

    Returns:
        Configured AsyncAnthropic client instance.

    Example:
        >>> client = create_async_client()
    """
    logger.info("Initializing async Anthropic client (max_retries=%d, timeout=%.0fs)", max_retries, timeout)

    client = AsyncAnthropic(
        api_key=api_key,
        max_retries=max_retries,
        timeout=timeout,
    )

    logger.debug("Async client initialized with base URL: %s", client.base_url)
    return client
