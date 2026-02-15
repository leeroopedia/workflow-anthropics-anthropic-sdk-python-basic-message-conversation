"""Unit tests for response processing utilities.

These tests use mock objects to avoid making real API calls.
"""

import unittest
from unittest.mock import MagicMock


class TestExtractText(unittest.TestCase):
    """Tests for extract_text function."""

    def _make_message(self, texts: list[str]) -> MagicMock:
        """Create a mock Message with TextBlock content."""
        blocks = []
        for text in texts:
            block = MagicMock()
            block.text = text
            block.__class__.__name__ = "TextBlock"
            # Make isinstance check work for TextBlock
            blocks.append(block)

        message = MagicMock()
        message.content = blocks
        return message

    def test_single_text_block(self) -> None:
        from anthropic.types import TextBlock

        block = TextBlock(type="text", text="Hello world", citations=None)
        message = MagicMock()
        message.content = [block]

        from src.messaging.response import extract_text
        result = extract_text(message)
        self.assertEqual(result, "Hello world")

    def test_empty_content(self) -> None:
        message = MagicMock()
        message.content = []

        from src.messaging.response import extract_text
        result = extract_text(message)
        self.assertEqual(result, "")


class TestExtractUsage(unittest.TestCase):
    """Tests for extract_usage function."""

    def test_basic_usage(self) -> None:
        message = MagicMock()
        message.usage.input_tokens = 10
        message.usage.output_tokens = 20
        # Remove cache attributes
        del message.usage.cache_creation_input_tokens
        del message.usage.cache_read_input_tokens

        from src.messaging.response import extract_usage
        result = extract_usage(message)

        self.assertEqual(result["input_tokens"], 10)
        self.assertEqual(result["output_tokens"], 20)
        self.assertNotIn("cache_creation_input_tokens", result)


if __name__ == "__main__":
    unittest.main()
