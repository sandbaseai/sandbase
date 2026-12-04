# xAI: Grok 4.3 API: pricing, parameters and code examples

`x-ai/grok-4.3` · LLM · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.25 input / $2.5 output per 1M tokens · **Modes:** sync

Grok 4.3 is an xAI reasoning model that xAI describes as fast and reliable, with strong tool calling and instruction following. It accepts text and image input with text output, offers a 1M-token context window, and supports configurable reasoning effort that can be switched off or raised, defaulting to low. It suits agentic workflows, long-document analysis and high-volume instruction-following tasks, while Grok 4.5 through 4.7 later took over as xAI's flagship for coding.

## Pricing

- Input **$1.25** / output **$2.5** per 1M tokens (USD)
- cache read multiplier: 0.16

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-4.3", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='x-ai/grok-4.3', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "x-ai/grok-4.3", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "x-ai/grok-4.3", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Grok 4.3 is an xAI model in the Grok 4 line with a 1,000,000-token context window and optional reasoning. xAI's API docs describe it as a "fast, reliable model with strong tool calling and instruction following capabilities." xAI has published no announcement post for it, and later models (Grok 4.5 to 4.7) took over as its coding flagships.

### Model specs

| Spec | Value |
|---|---|
| Developer | xAI (SpaceXSI) |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 1,000,000 tokens per request (`max_tokens`) |
| Thinking | Configurable with `reasoning_effort`, default `low`; `none` turns reasoning off (the only Grok 4.x model that allows this). See notes on the upper levels. |
| Vendor model ID | `grok-4.3` (alias `grok-4.3-latest`) |

### Key capabilities

These points come from xAI's API model docs and reasoning guide. xAI has not published an announcement or benchmarks for this model.

- **Tool calling and instruction following.** xAI's model page names these as its strengths and lists function calling and structured outputs as supported.
- **Reasoning on demand.** It defaults to `low` effort and accepts `none`, so it can answer without spending reasoning tokens, unlike Grok 4.5 to 4.7, which return a 400 error for `none`.
- **1M context at a lower price.** It has double the context of Grok 4.7 and costs $1.25 input and $2.50 output per 1M tokens for prompts under 200k, against $2 and $6 for Grok 4.7.
- **Image input.** It accepts text and images and returns text.

### When to use it

- High-volume tool calling and instruction-following tasks where cost per request matters.
- Long documents or large codebases that need more than 500,000 tokens of context.
- Simple requests where reasoning can be switched off with `reasoning_effort: "none"`.
- For harder coding and agent work, xAI positions Grok 4.7 as its most capable model.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="x-ai/grok-4.3",
    messages=[{"role": "user", "content": "Extract the invoice number, date and total from this text as JSON: Invoice INV-2291, issued 2026-03-14, amount due $1,284.50."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 515 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Classify each support ticket as billing, bug or feature request, one label per line: 1) I was charged twice this month. 2) The export button does nothing. 3) Please add dark mode." through Chat Completions, trimmed.

```json
{
  "id": "8b51663c-3a85…",
  "object": "chat.completion",
  "model": "x-ai/grok-4.3",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "billing\nbug\nfeature request"
      }
    }
  ],
  "usage": {
    "completion_tokens": 208,
    "completion_tokens_details": {
      "reasoning_tokens": 202
    },
    "prompt_tokens": 237,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 128
    },
    "total_tokens": 445
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.25 |
| Output | $2.50 |
| Cached input (read) | $0.20 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Grok 4.5](/models/x-ai/grok-4.5): newer coding-focused model with a 500k context and always-on reasoning
- [Grok 4.7](/models/x-ai/grok-4.7): xAI's current flagship, stronger on coding but about 2.4x the output price and half the context

---
Machine-readable: [`catalog/models/x-ai/grok-4.3.json`](../../../catalog/models/x-ai/grok-4.3.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-4.3
