"""Example: using a system prompt to set the assistant's behavior."""

from anthropic import Anthropic

client = Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    system="You are a helpful assistant that responds in haiku format (5-7-5 syllable pattern).",
    messages=[
        {"role": "user", "content": "Tell me about the ocean."},
    ],
)

print(response.content[0].text)
print(f"\nModel: {response.model}")
print(f"Stop reason: {response.stop_reason}")
