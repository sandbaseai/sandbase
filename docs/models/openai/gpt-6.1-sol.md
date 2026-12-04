# OpenAI: GPT-6.1 Sol API: pricing, parameters and code examples

`openai/gpt-6.1-sol` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

GPT-6.1 Sol is OpenAI's upgrade to GPT-6 Sol, introduced at DevDay 2026 and positioned between GPT-6 Astra and GPT-6 Luna, with text and image input. OpenAI says it delivers near-Astra performance for complex coding, computer use and professional work, and recommends comparing it with Astra on your own tasks. Pick it for demanding agentic work at scale when Astra's full depth is not required; it always reasons at least at a low level and has no reasoning-off option.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6.1-sol", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.1-sol', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.1-sol", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.1-sol", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.1 Sol is OpenAI's upgrade to GPT-6 Sol, announced at DevDay on September 29, 2026. OpenAI calls it "a major upgrade to GPT-6 Sol" with "exceptionally strong performance on agentic coding", and its docs describe it as offering "near-Astra performance for complex work at a lower cost." It was trained with the same data and methods as GPT-6 Astra, according to its system card addendum.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 29, 2026 |
| Status | Superseded by GPT-6.2 Sol (November 17, 2026) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | April 30, 2026 |
| Thinking | `reasoning_effort` `low`, `medium` (default), `high`, `xhigh`, `max`; no `none` option |
| Vendor model ID | `gpt-6.1-sol` |

### Key capabilities

These points come from OpenAI's DevDay 2026 recap, the GPT-6.1 Sol system card addendum and the model docs page.

- **Agentic coding.** OpenAI highlights agentic coding as its main strength, along with computer use and professional work, and says it brings "near-Astra intelligence to everyone."
- **Closer to Astra than GPT-6 Sol.** In the system card, its research debugging score is 75.52%, compared with 78.05% for GPT-6 Astra and 64.20% for GPT-6 Sol.
- **Health questions.** OpenAI reports HealthBench Professional 64.2 and HealthBench Hard 36.2 (length-adjusted), 3.4 and 6.1 points above GPT-6 Sol and within 0.5 points of GPT-6 Astra.
- **Always reasons.** Unlike GPT-6 Sol and GPT-6.1 Terra, it has no `none` effort level; the lowest setting is `low`.

### When to use it

- Complex coding, computer use and professional work, which the docs name as its recommended uses.
- Agent workflows that need more than GPT-6 Sol but not GPT-6 Astra's price.
- Workloads already validated on GPT-6.1 Sol. For new work, GPT-6.2 Sol is OpenAI's newer Sol model at the same price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.1-sol",
    messages=[{"role": "user", "content": "Refactor this Express route handler to use async/await and proper error handling, and explain the changes."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 13 reasoning tokens. |

### Example response

Real response to "In JavaScript, for (var i = 0; i < 3; i++) setTimeout(() => console.log(i), 0); prints 3 3 3. Explain why in one sentence and give the one-line fix." through Chat Completions, trimmed.

```json
{
  "id": "fb6ea953-90ba…",
  "object": "chat.completion",
  "model": "openai/gpt-6.1-sol",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "`var` gives all callbacks the same function-scoped `i`, which is `3` by the time they run; use `let` to create a separate binding for each…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 72,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 56,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 128
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.10 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.2 Sol](/models/openai/gpt-6.2-sol): the newer Sol model at the same token price
- [GPT-6 Sol](/models/openai/gpt-6-sol): the original GPT-6 Sol, which also offers a `none` effort level
- [GPT-6.1 Sol Pro](/models/openai/gpt-6.1-sol-pro): the same model in pro mode, for difficult single requests

---
Machine-readable: [`catalog/models/openai/gpt-6.1-sol.json`](../../../catalog/models/openai/gpt-6.1-sol.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.1-sol
