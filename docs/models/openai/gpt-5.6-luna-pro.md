# OpenAI: GPT-5.6 Luna Pro API: pricing, parameters and code examples

`openai/gpt-5.6-luna-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 input / $1.2 output per 1M tokens · **Modes:** sync

GPT-5.6 Luna Pro is the same GPT-5.6 Luna model, OpenAI's smallest GPT-5.6 tier, served in OpenAI's pro reasoning mode rather than as different weights. In pro mode the model performs more work on each request before returning a single final answer, which OpenAI says can improve reliability on difficult tasks at the expense of higher latency and token usage. Use it when Luna's speed tier is preferred but a particular request is hard; keep standard Luna for routine, high-volume traffic.

## Pricing

- Input **$0.2** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.6-luna-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.6-luna-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.6-luna-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.6-luna-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.6 Luna Pro is GPT-5.6 Luna, the smallest tier of OpenAI's GPT-5.6 family released on July 9, 2026, run in OpenAI's `pro` reasoning mode instead of the default `standard` mode. GPT-5.6 Luna itself is described as "our fastest and most affordable model" and "optimized for cost-sensitive workloads". OpenAI's reasoning guide says pro mode suits "difficult tasks that need more model work and can tolerate higher latency and token usage."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | July 9, 2026 (GPT-5.6 Luna) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | February 16, 2026 |
| Thinking | `reasoning.mode`: `pro`; `reasoning.effort`: `none`, `low`, `medium` (default in both modes), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-5.6-luna` with `reasoning.mode` set to `pro` (Responses API) |

### Key capabilities

These points come from OpenAI's reasoning guide, the GPT-5.6 Luna model page and the GPT-5.6 announcement.

- **Pro execution on the nano-class tier.** OpenAI's docs say GPT-5.6 Luna roughly corresponds to the nano tier of earlier GPT-5 families. Pro mode keeps that model and spends more model work on each request, which raises token usage and cost.
- **Billing at Luna's rates.** OpenAI says pro mode aggregates the model work performed to produce the final answer and bills it at the model's standard token rates, so cost grows with the extra work rather than through a separate price.
- **Independent effort setting.** Mode and `reasoning.effort` are separate controls, and OpenAI says GPT-5.6 defaults to `medium` effort in both modes.
- **Luna's base results.** In its launch table OpenAI reports GPT-5.6 Luna at 62.7% on SWE-Bench Pro and 78.6% on FrontierMath Tier 1 to 3 in standard mode; Luna's long-context recall is weaker than Terra's (41.3% on MRCR v2 at 512K to 1M).

### When to use it

- Hard individual requests in a pipeline that otherwise runs on standard GPT-5.6 Luna.
- Offline or batch reasoning steps where extra latency is acceptable.
- Keep standard GPT-5.6 Luna for routine, high-volume traffic, since pro mode adds latency and tokens on every call.
- For a newer and cheaper Luna, OpenAI released GPT-6 Luna; the GPT-6 Luna Pro entry runs it in pro mode.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.6-luna-pro",
    messages=[{"role": "user", "content": "Schedule four meetings across three rooms so nobody is double-booked, given these attendee lists and time slots."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 27 reasoning tokens at `low` and 138 at `high`. |

### Example response

Real response to "A farmer must ferry a fox, a goose and a sack of grain across a river in a boat that holds him plus one item. The fox cannot be left alone with the goose, nor the goose with the grain. List the crossings in order, one per line." through Chat Completions, trimmed.

```json
{
  "id": "78070ddb-24f5…",
  "object": "chat.completion",
  "model": "openai/gpt-5.6-luna-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Farmer takes the goose across.  \n2. Farmer returns alone.  \n3. Farmer takes the fox across.  \n4. Farmer brings the goose back.  \n5. Farmer takes the grain…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 400,
    "completion_tokens_details": {
      "reasoning_tokens": 205
    },
    "prompt_tokens": 2029,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2429
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.20 |
| Output | $1.20 |
| Cached input (read) | $0.02 |
| Cache write, 5-minute | $0.25 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.6 Luna](/models/openai/gpt-5.6-luna): the same model in standard mode, faster and cheaper per request
- [GPT-6 Luna Pro](/models/openai/gpt-6-luna-pro): pro mode on the newer GPT-6 Luna
- [GPT-5.6 Terra Pro](/models/openai/gpt-5.6-terra-pro): pro mode on the stronger GPT-5.6 Terra tier

---
Machine-readable: [`catalog/models/openai/gpt-5.6-luna-pro.json`](../../../catalog/models/openai/gpt-5.6-luna-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.6-luna-pro
