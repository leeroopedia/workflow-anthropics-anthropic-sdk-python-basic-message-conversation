#!/usr/bin/env python3
"""
Run an interactive multi-turn conversation with Claude.

Starts a REPL where you can type messages and receive responses,
with the full conversation history maintained across turns.

Usage:
    python scripts/multi_turn.py
    python scripts/multi_turn.py --system "You are a helpful coding tutor"
    python scripts/multi_turn.py --model claude-sonnet-4-20250514 --max-tokens 2048
    python scripts/multi_turn.py --help

Commands during conversation:
    /history  - Show conversation history
    /tokens   - Show cumulative token usage
    /reset    - Clear conversation and start over
    /quit     - Exit the conversation
"""

import argparse
import logging
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.client.factory import create_client
from src.conversation.manager import ConversationManager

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
    parser.add_argument("--model", default="claude-sonnet-4-20250514", help="Model identifier (default: claude-sonnet-4-20250514)")
    parser.add_argument("--max-tokens", type=int, default=1024, help="Maximum response tokens per turn (default: 1024)")
    parser.add_argument("--system", default=None, help="System prompt for the conversation")
    parser.add_argument("--api-key", default=None, help="Anthropic API key (default: ANTHROPIC_API_KEY env var)")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    client = create_client(api_key=args.api_key)
    convo = ConversationManager(
        client=client,
        model=args.model,
        max_tokens=args.max_tokens,
        system=args.system,
    )

    print(f"Multi-turn conversation with {args.model}")
    if args.system:
        print(f"System prompt: {args.system}")
    print("Type /quit to exit, /history to see messages, /tokens for usage, /reset to restart.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue

        if user_input == "/quit":
            print("Exiting.")
            break
        elif user_input == "/history":
            for msg in convo.messages:
                role = msg["role"]
                content = msg["content"]
                if isinstance(content, str):
                    display = content
                elif isinstance(content, list):
                    display = " ".join(
                        block.text if hasattr(block, "text") else str(block)
                        for block in content
                    )
                else:
                    display = str(content)
                print(f"  [{role}] {display[:200]}{'...' if len(str(display)) > 200 else ''}")
            print()
            continue
        elif user_input == "/tokens":
            tokens = convo.total_tokens
            print(f"  Input: {tokens['input_tokens']} | Output: {tokens['output_tokens']} | Total: {tokens['total']}\n")
            continue
        elif user_input == "/reset":
            convo.reset()
            print("Conversation cleared.\n")
            continue

        try:
            response_text = convo.send(user_input)
            print(f"\nClaude: {response_text}\n")
        except Exception as e:
            logger.error("Error: %s", e)
            print(f"\nError: {e}\n")
            # Remove the failed user message from history
            if convo.messages and convo.messages[-1]["role"] == "user":
                convo._messages.pop()

    tokens = convo.total_tokens
    print(f"\nSession summary: {convo.turn_count} turns, {tokens['total']} total tokens")


if __name__ == "__main__":
    main()
