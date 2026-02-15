"""Example: multi-turn conversation maintaining message history."""

from anthropic import Anthropic

client = Anthropic()

# First turn
response1 = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello! My name is Alice."},
    ],
)
print(f"Turn 1: {response1.content[0].text}\n")

# Second turn - include previous messages for context
response2 = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello! My name is Alice."},
        {"role": response1.role, "content": response1.content},
        {"role": "user", "content": "What's my name?"},
    ],
)
print(f"Turn 2: {response2.content[0].text}\n")

# Third turn - continue building conversation history
response3 = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello! My name is Alice."},
        {"role": response1.role, "content": response1.content},
        {"role": "user", "content": "What's my name?"},
        {"role": response2.role, "content": response2.content},
        {"role": "user", "content": "Can you spell it backwards?"},
    ],
)
print(f"Turn 3: {response3.content[0].text}")
