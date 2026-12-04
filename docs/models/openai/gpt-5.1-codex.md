# OpenAI: GPT-5.1-Codex API: pricing, parameters and code examples

`openai/gpt-5.1-codex` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.25 input / $10 output per 1M tokens · **Modes:** sync

GPT-5.1-Codex is a version of OpenAI's GPT-5.1 optimized for agentic coding in Codex and similar environments, released in November 2025 with text and image input and text output. It targets autonomous, long-running software engineering work inside coding agents and tools, and OpenAI notes its underlying snapshot is updated over time. Pick it over general GPT-5.1 when building coding agents; OpenAI serves it through the Responses API only.

## Pricing

- Input **$1.25** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.1-codex", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.1-codex', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.1-codex", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.1-codex", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.1-Codex is OpenAI's coding-agent version of GPT-5.1, released to the Responses API on November 13, 2025 together with GPT-5.1-Codex-Mini. OpenAI's docs call it "A version of GPT-5.1 optimized for agentic coding in Codex," and the launch post says the Codex models "are optimized for long-running, agentic coding tasks in Codex or Codex-like harnesses." OpenAI lists it as shut down in its own API since July 23, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | November 13, 2025 |
| Status | Shut down in OpenAI's API on July 23, 2026; OpenAI recommends `gpt-5.6-sol` |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | September 30, 2024 |
| Thinking | Reasoning model with reasoning tokens |
| Vendor model ID | `gpt-5.1-codex` |

### Key capabilities

These points come from OpenAI's GPT-5.1 for developers post, the API changelog and the GPT-5.1-Codex model page.

- **Tuned for coding agents.** OpenAI says GPT-5.1 "excels at most coding tasks," while the Codex variants target long-running agentic coding inside Codex-style harnesses.
- **Responses API only, updated in place.** OpenAI says it is "available in the Responses API only and the underlying model snapshot will be regularly updated."
- **Part of a Codex lineup.** It shipped with `gpt-5.1-codex-mini`, and OpenAI later added `gpt-5.1-codex-max` for long-horizon coding.
- **Features.** Streaming, function calling and Structured Outputs are supported; fine-tuning and predicted outputs are not.

### When to use it

- Coding agents built around a Codex-like harness.
- Multi-step code changes such as refactors and test fixes.
- Existing integrations that still call this model.
- OpenAI has shut it down and names GPT-5.6 Sol as the replacement; GPT-5.3-Codex is a newer Codex model on SandBase.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.1-codex",
    messages=[{"role": "user", "content": "Add input validation to this Express route so that a missing 'email' field returns HTTP 400: app.post('/signup', (req, res) => { createUser(req.body); res.sendStatus(201); });"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 107 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Write a one-line bash command that counts the .py files under the current directory, recursively." through Chat Completions, trimmed.

```json
{
  "id": "10915004-1831…",
  "object": "chat.completion",
  "model": "openai/gpt-5.1-codex",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "You can use the following one-line command in bash:\n\n```bash\nfind . -type f -name '*.py' | wc -l\n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 74,
    "completion_tokens_details": {
      "reasoning_tokens": 90
    },
    "prompt_tokens": 25,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 99
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.25 |
| Output | $10.00 |
| Cached input (read) | $0.125 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.3-Codex](/models/openai/gpt-5.3-codex): a later Codex model with stronger coding and computer use.
- [GPT-5.1](/models/openai/gpt-5.1): the general GPT-5.1 model it is based on.
- [GPT-5.6 Sol](/models/openai/gpt-5.6-sol): OpenAI's recommended replacement after the shutdown.

---
Machine-readable: [`catalog/models/openai/gpt-5.1-codex.json`](../../../catalog/models/openai/gpt-5.1-codex.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.1-codex
