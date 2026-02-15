"""Example: asynchronous message sending with AsyncAnthropic."""

import asyncio

from anthropic import AsyncAnthropic


async def main() -> None:
    client = AsyncAnthropic()

    response = await client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": "Explain async/await in Python in 2 sentences."},
        ],
    )

    print(response.content[0].text)
    print(f"\nTokens: {response.usage.input_tokens} in, {response.usage.output_tokens} out")


if __name__ == "__main__":
    asyncio.run(main())
