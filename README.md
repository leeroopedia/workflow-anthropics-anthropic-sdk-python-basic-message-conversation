# Basic Message Conversation with Claude

> Send single-turn and multi-turn messages to Claude using the Anthropic Python SDK Messages API.

## Overview

### What is this?

A ready-to-run workflow for having conversations with Anthropic's Claude AI through the official Python SDK. It covers everything from sending a single question to maintaining a full back-and-forth dialogue with conversation history.

### Why use this?

Integrating Claude into a Python application requires understanding the SDK's client setup, message formatting, response parsing, and conversation state management. This workflow packages those patterns into a clean, modular codebase so you can get started quickly and adapt the code to your own projects without re-reading the SDK documentation.

### When to use this?

Use this workflow when you need to:

- Add Claude-powered text generation to a Python application
- Build a chatbot or conversational interface
- Prototype with the Anthropic Messages API

**Example use cases:**
- Question-answering systems
- Content generation (summaries, drafts, translations)
- Interactive chatbots with multi-turn context
- Scripted AI assistants with system-prompt-driven behavior

---

## Quick Start

### Prerequisites

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-anthropics-anthropic-sdk-python-basic-message-conversation.git
cd workflow-anthropics-anthropic-sdk-python-basic-message-conversation
pip install -r requirements.txt
```

### Set your API key

```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

### Basic Usage

**Single message:**

```bash
python scripts/single_turn.py "What is the capital of France?"
```

**Interactive conversation:**

```bash
python scripts/multi_turn.py
```

**With a system prompt:**

```bash
python scripts/multi_turn.py --system "You are a helpful coding tutor"
```

---

## Project Structure

```
workflow-anthropics-anthropic-sdk-python-basic-message-conversation/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── default.yaml              # Default model and client settings
├── src/
│   ├── __init__.py
│   ├── client/
│   │   ├── __init__.py
│   │   └── factory.py            # Client initialization (sync & async)
│   ├── messaging/
│   │   ├── __init__.py
│   │   ├── request.py            # Message construction and API execution
│   │   └── response.py           # Response text/usage extraction
│   └── conversation/
│       ├── __init__.py
│       └── manager.py            # Multi-turn conversation state management
├── scripts/
│   ├── single_turn.py            # CLI for one-shot messages
│   └── multi_turn.py             # Interactive conversation REPL
├── examples/
│   ├── basic_hello.py            # Minimal single-message example
│   ├── multi_turn_hello.py       # Multi-turn example with raw SDK calls
│   ├── with_system_prompt.py     # System prompt example
│   └── async_example.py          # Async client usage
└── tests/
    ├── __init__.py
    └── test_response.py          # Unit tests for response processing
```

**Why this structure?** The workflow is an API integration pattern, so the code is organized by responsibility: `client/` handles connection setup, `messaging/` handles request/response, and `conversation/` manages multi-turn state. Scripts provide CLI entry points, while examples show raw SDK usage for reference.

---

## Configuration

### Config file

Edit `config/default.yaml` to change defaults:

```yaml
client:
  max_retries: 2
  timeout: 600

model: "claude-sonnet-4-20250514"
max_tokens: 1024
# system_prompt: "You are a helpful assistant."
# temperature: 1.0
```

### Command-line overrides

All scripts accept CLI arguments that override config defaults:

| Flag | Description | Default |
|------|-------------|---------|
| `--model` | Model identifier | `claude-sonnet-4-20250514` |
| `--max-tokens` | Maximum response tokens | `1024` |
| `--system` | System prompt | None |
| `--temperature` | Sampling temperature (0.0-1.0) | API default |
| `--api-key` | API key (overrides env var) | `ANTHROPIC_API_KEY` env var |
| `--verbose` | Enable debug logging | Off |

### Environment variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key (required) |

---

## Detailed Usage

### Step-by-step: Single-turn message

1. **Client initialization** — `create_client()` creates an `Anthropic` instance, reading the API key from `ANTHROPIC_API_KEY`.
2. **Request construction** — `send_message()` builds the request with model, max_tokens, messages, and optional parameters.
3. **API execution** — The SDK sends a POST to `/v1/messages` and returns a typed `Message` object.
4. **Response processing** — `extract_text()` pulls the text content; `extract_usage()` returns token counts.

```python
from src.client import create_client
from src.messaging import send_message, extract_text

client = create_client()
response = send_message(client, messages=[{"role": "user", "content": "Hello!"}])
print(extract_text(response))
```

### Step-by-step: Multi-turn conversation

The `ConversationManager` maintains the full message history and sends it with each request:

```python
from src.client import create_client
from src.conversation import ConversationManager

client = create_client()
convo = ConversationManager(client, system="You are a helpful tutor.")

print(convo.send("What is Python?"))
print(convo.send("How does it compare to JavaScript?"))
print(convo.total_tokens)
```

### Interactive REPL commands

When running `scripts/multi_turn.py`:

| Command | Action |
|---------|--------|
| `/history` | Show conversation messages |
| `/tokens` | Show cumulative token usage |
| `/reset` | Clear history and start over |
| `/quit` | Exit |

---

## Workflow Steps (SDK Reference)

| # | Step | SDK API | Description |
|---|------|---------|-------------|
| 1 | Client Initialization | `Anthropic()` / `AsyncAnthropic()` | Create client with auth and connection config |
| 2 | Message Request | `messages.create(model, max_tokens, messages, ...)` | Build and send the request payload |
| 3 | API Execution | POST `/v1/messages` | HTTP call with retries and timeout |
| 4 | Response Processing | `Message.content`, `Message.usage` | Extract text blocks and token counts |
| 5 | Multi-turn Management | Append `MessageParam` dicts | Accumulate history for contextual follow-ups |

---

## Development

### Running Tests

```bash
python -m pytest tests/ -v
```

### Syntax Check

```bash
python -m py_compile src/client/factory.py
python -m py_compile src/messaging/request.py
python -m py_compile src/messaging/response.py
python -m py_compile src/conversation/manager.py
```

---

## References

- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) — Official SDK repository
- [Messages API documentation](https://docs.anthropic.com/en/api/messages) — API reference
- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) — Additional examples

---

## License

MIT
