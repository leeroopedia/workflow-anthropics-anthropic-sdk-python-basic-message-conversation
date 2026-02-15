"""Minimal example: send a single message and print the response."""

from anthropic import Anthropic

client = Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello! What's the weather like on Mars?"}
    ],
)

# Print the text response
print(response.content[0].text)

# Print token usage
print(f"\nTokens used: {response.usage.input_tokens} in, {response.usage.output_tokens} out")
