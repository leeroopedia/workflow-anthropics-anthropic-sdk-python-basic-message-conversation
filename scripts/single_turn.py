#!/usr/bin/env python3
"""
Send a single-turn message to Claude and display the response.

Usage:
    python scripts/single_turn.py "What is the capital of France?"
    python scripts/single_turn.py --model claude-sonnet-4-20250514 --max-tokens 2048 "Explain quantum computing"
    python scripts/single_turn.py --system "You are a pirate" "Tell me about the ocean"
    python scripts/single_turn.py --help
"""

import argparse
import logging
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.client.factory import create_client
from src.messaging.request import send_message
from src.messaging.response import extract_text, extract_usage

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("prompt", help="The message to send to Claude")
    parser.add_argument("--model", default="claude-sonnet-4-20250514", help="Model identifier (default: claude-sonnet-4-20250514)")
    parser.add_argument("--max-tokens", type=int, default=1024, help="Maximum response tokens (default: 1024)")
    parser.add_argument("--system", default=None, help="System prompt")
    parser.add_argument("--temperature", type=float, default=None, help="Sampling temperature (0.0-1.0)")
    parser.add_argument("--api-key", default=None, help="Anthropic API key (default: ANTHROPIC_API_KEY env var)")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    client = create_client(api_key=args.api_key)

    response = send_message(
        client=client,
        messages=[{"role": "user", "content": args.prompt}],
        model=args.model,
        max_tokens=args.max_tokens,
        system=args.system,
        temperature=args.temperature,
    )

    text = extract_text(response)
    usage = extract_usage(response)

    print("\n" + text + "\n")
    print(f"--- Stop reason: {response.stop_reason} | Tokens: {usage['input_tokens']} in / {usage['output_tokens']} out ---")


if __name__ == "__main__":
    main()
