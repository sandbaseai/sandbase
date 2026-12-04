# OpenAI: GPT-6 Astra Pro API: pricing, parameters and code examples

`openai/gpt-6-astra-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $10 input / $50 output per 1M tokens · **Modes:** sync

GPT-6 Astra Pro is the same GPT-6 Astra model, OpenAI's most capable GPT-6 tier, served in OpenAI's pro reasoning mode rather than as different weights. In pro mode the model does more work on each request before returning one final answer, which OpenAI suggests for complex optimization, high-value coding or review, and deep analysis. Expect higher latency and token usage than standard Astra, so reserve it for problems where a marginal quality gain changes the outcome.

## Pricing

- Input **$10** / output **$50** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6-astra-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6-astra-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6-astra-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6-astra-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6 Astra Pro is GPT-6 Astra run in OpenAI's pro reasoning mode via `reasoning.mode: "pro"` in the Responses API. GPT-6 Astra, released on September 3, 2026, was introduced as "the world's most intelligent and aligned model" and is described in OpenAI's docs as "A reasoning model for complex coding and professional work." OpenAI has since released GPT-6.2 Astra as the newer Astra model.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 3, 2026 (GPT-6 Astra) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | April 30, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API); `reasoning.effort` `low`, `medium`, `high`, `xhigh`, `max`, no `none` |
| Vendor model ID | `gpt-6-astra` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-6 Astra announcement.

- **Pro mode with Astra's limits.** OpenAI's GPT-6 guide lists pro mode among supported features. GPT-6 Astra does not accept custom `temperature`, `top_p` or `logprobs`, and tool calling requires the Responses API.
- **Math and reasoning.** OpenAI reports 98% on FrontierMath Tier 4 and 99.9% on ARC-AGI-3, and says it has helped solve open problems in mathematics.
- **Computer use.** In OpenAI's latency simulations on OSWorld 2.0 it scored 72.6% at roughly 40 minutes per task, against 65.7% at roughly 75 minutes for GPT-5.6 Sol.
- **Alignment monitoring.** On a test of going beyond the authorized scope in impossible tasks, OpenAI says GPT-6 Astra did so in 0% of cases versus 48% for GPT-5.6 Sol without safeguards; misalignment monitoring can raise alerts or stop a conversation.

### When to use it

- Hard math, proofs and quantitative research that justify the extra time.
- Scientific data analysis where a single careful conclusion is needed.
- Long computer-use or research tasks that must stay within scope.
- OpenAI's GPT-6.2 Astra has 20% lower input and output prices than GPT-6 Astra, so GPT-6.2 Astra Pro is the newer pro option; use standard GPT-6 Astra for routine requests.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6-astra-pro",
    messages=[{"role": "user", "content": "Prove that the sum of the first n odd numbers equals n squared."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 68 reasoning tokens. |

### Example response

Real response to "What is the smallest positive integer that leaves remainder 2 when divided by 3, 4 and 5? Give the number and a one-line check." through Chat Completions, trimmed.

```json
{
  "id": "52e99bd2-3ab2…",
  "object": "chat.completion",
  "model": "openai/gpt-6-astra-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**2.** Check: \\(2=0\\cdot3+2=0\\cdot4+2=0\\cdot5+2\\)."
      }
    }
  ],
  "usage": {
    "completion_tokens": 147,
    "completion_tokens_details": {
      "reasoning_tokens": 52
    },
    "prompt_tokens": 1662,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1809
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $10.00 |
| Output | $50.00 |
| Cached input (read) | $1.00 |
| Cache write, 5-minute | $12.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6 Astra](/models/openai/gpt-6-astra): the same model in standard mode.
- [GPT-6.2 Astra Pro](/models/openai/gpt-6.2-astra-pro): the newer Astra in pro mode at lower token prices.
- [GPT-6 Sol Pro](/models/openai/gpt-6-sol-pro): the GPT-6 Sol tier in pro mode, cheaper per token.

---
Machine-readable: [`catalog/models/openai/gpt-6-astra-pro.json`](../../../catalog/models/openai/gpt-6-astra-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6-astra-pro
