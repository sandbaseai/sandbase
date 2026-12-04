# OpenAI: GPT-6 Sol Pro API: pricing, parameters and code examples

`openai/gpt-6-sol-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

GPT-6 Sol Pro is the same GPT-6 Sol model, the middle tier of OpenAI's GPT-6 family, served in OpenAI's pro reasoning mode rather than as a separate model. Pro mode does more model work on each request before returning a single final answer, which OpenAI suggests for difficult coding, review and deep analysis where quality outweighs speed. It adds latency and token usage compared with standard GPT-6 Sol, and OpenAI's docs point to GPT-6.1 Sol as the updated Sol model.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6-sol-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6-sol-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6-sol-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6-sol-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6 Sol Pro is GPT-6 Sol run in OpenAI's pro reasoning mode via `reasoning.mode: "pro"` in the Responses API. GPT-6 Sol, released on September 22, 2026, is "Built to power complex coding and agentic workflows" and was trained with similar methods to GPT-6 Astra to bring its advances to a faster, cheaper model. OpenAI's model page now points to GPT-6.1 Sol as "the newer Sol model."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 22, 2026 (GPT-6 Sol) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | April 20, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API); `reasoning.effort` `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-6-sol` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-6 Sol and Luna announcement.

- **Pro mode on the first GPT-6 Sol.** Pro mode runs only in the Responses API. On Chat Completions, OpenAI says GPT-6 Sol supports function calling only with `reasoning_effort` set to `none`.
- **Agent benchmarks.** OpenAI reports 56.4% on Agents' Last Exam and 68.8% on DeepSWE v1.1 at max effort, and 60.5% on OSWorld 2.0 offline at `xhigh`.
- **Fewer factual mistakes.** On OpenAI's internal factuality eval, GPT-6 Sol makes about half as many mistakes as its predecessor.
- **Image fix after launch.** OpenAI fixed an image-encoding bug on September 25, 2026 that had degraded GPT-6 Sol's image understanding, and recommends rerunning evaluations that use images.

### When to use it

- Difficult coding and agent workflows on an existing GPT-6 Sol integration.
- Business workflows across many tools where a careful final answer matters.
- Comparing pro and standard mode on GPT-6 Sol before migrating.
- OpenAI points to GPT-6.1 Sol as the newer Sol model, so GPT-6.1 Sol Pro is usually the better pick; use standard GPT-6 Sol for routine work.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6-sol-pro",
    messages=[{"role": "user", "content": "Plan the steps to migrate a Flask app from SQLite to PostgreSQL with zero downtime."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 11 reasoning tokens at `low` and 36 at `high`. |

### Example response

Real response to "Is 2,147,483,647 a prime number? Answer yes or no and name the type of prime it is in one sentence." through Chat Completions, trimmed.

```json
{
  "id": "b6b46e85-9998…",
  "object": "chat.completion",
  "model": "openai/gpt-6-sol-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Yes, 2,147,483,647 is a Mersenne prime."
      }
    }
  ],
  "usage": {
    "completion_tokens": 178,
    "completion_tokens_details": {
      "reasoning_tokens": 115
    },
    "prompt_tokens": 1595,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1773
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6 Sol](/models/openai/gpt-6-sol): the same model in standard mode.
- [GPT-6.1 Sol Pro](/models/openai/gpt-6.1-sol-pro): the newer Sol in pro mode, which OpenAI's docs point to.
- [GPT-6 Astra Pro](/models/openai/gpt-6-astra-pro): the GPT-6 Astra tier in pro mode for the hardest work.

---
Machine-readable: [`catalog/models/openai/gpt-6-sol-pro.json`](../../../catalog/models/openai/gpt-6-sol-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6-sol-pro
