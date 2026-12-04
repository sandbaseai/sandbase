# OpenAI: GPT-6 Luna Pro API: pricing, parameters and code examples

`openai/gpt-6-luna-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0.5 output per 1M tokens · **Modes:** sync

GPT-6 Luna Pro is the same GPT-6 Luna model, OpenAI's most efficient GPT-6 tier, served in OpenAI's pro reasoning mode instead of standard mode. Pro mode spends more model work per request and returns one final answer, which OpenAI says can improve reliability on difficult tasks while raising latency and token usage. It suits occasional hard requests in a Luna-based workload; for routine, latency-sensitive or high-volume traffic, OpenAI recommends standard mode.

## Pricing

- Input **$0.1** / output **$0.5** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6-luna-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6-luna-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6-luna-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6-luna-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6 Luna Pro is GPT-6 Luna, OpenAI's most efficient GPT-6 tier released on September 22, 2026, run in OpenAI's `pro` reasoning mode instead of the default `standard` mode. OpenAI's reasoning guide says pro mode is meant "for difficult tasks that need more model work and can tolerate higher latency and token usage." The weights, knowledge and tools are those of GPT-6 Luna; only the execution mode changes.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 22, 2026 (GPT-6 Luna) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 18, 2026 |
| Thinking | `reasoning.mode`: `pro`; `reasoning.effort`: `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-6-luna` with `reasoning.mode` set to `pro` (Responses API) |

### Key capabilities

These points come from OpenAI's reasoning guide, the GPT-6 Luna model page and the GPT-6 Sol and Luna announcement.

- **More model work per request.** OpenAI says pro mode "performs more model work than standard mode, increasing token usage and cost." The work spent to produce the final answer is billed at Luna's standard token rates.
- **Effort is a separate control.** OpenAI says reasoning mode and reasoning effort are independent: mode picks standard or pro execution, and `reasoning.effort` still sets how much the model reasons inside that mode.
- **Luna's base capability.** In standard mode at `max` effort, OpenAI reports 66.6% on DeepSWE 1.1 for Luna. Pro mode adds work on top of the same model rather than changing it.
- **Responses API only.** OpenAI documents the `standard` and `pro` modes for GPT-5.6 and GPT-6 models in the Responses API.

### When to use it

- Occasional hard requests inside a Luna-based workload, such as a tricky planning or reasoning step.
- Batch or background jobs that can wait longer for an answer in exchange for more model work.
- Keep standard GPT-6 Luna for routine, latency-sensitive or high-volume traffic, as OpenAI recommends pro mode only for difficult tasks.
- If a task is beyond Luna even in pro mode, GPT-6.1 Sol or GPT-6 Astra are OpenAI's stronger tiers.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6-luna-pro",
    messages=[{"role": "user", "content": "Plan the order of five delivery stops so the van returns to the depot within four hours, given these travel times between stops."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 30 reasoning tokens at `low` and 63 at `high`. |

### Example response

Real response to "Three trucks must deliver 7, 5 and 4 pallets. Each truck carries at most 6 pallets per trip and every trip takes 1 hour. What is the minimum number of hours to finish if all trucks work in parallel? Answer with the number and a two-line plan." through Chat Completions, trimmed.

```json
{
  "id": "89db9beb-ae53…",
  "object": "chat.completion",
  "model": "openai/gpt-6-luna-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "2 hours\n\nHour 1: Trucks deliver 6, 5, and 4 pallets.\nHour 2: The first truck delivers its remaining 1 pallet."
      }
    }
  ],
  "usage": {
    "completion_tokens": 439,
    "completion_tokens_details": {
      "reasoning_tokens": 339
    },
    "prompt_tokens": 1941,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2380
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.10 |
| Output | $0.50 |
| Cached input (read) | $0.01 |
| Cache write, 5-minute | $0.125 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6 Luna](/models/openai/gpt-6-luna): the same model in standard mode, faster and cheaper per request
- [GPT-6 Astra Pro](/models/openai/gpt-6-astra-pro): pro mode on the flagship Astra model, for the hardest problems
- [GPT-5.6 Luna Pro](/models/openai/gpt-5.6-luna-pro): pro mode on the previous Luna tier

---
Machine-readable: [`catalog/models/openai/gpt-6-luna-pro.json`](../../../catalog/models/openai/gpt-6-luna-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6-luna-pro
