# Qwen: Qwen3.8 Max Prime API: pricing, parameters and code examples

`alibaba/qwen3.8-max-prime` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $4 input / $12 output per 1M tokens · **Modes:** sync

Qwen3.8 Max Prime is the Fast mode (Prime) serving option for Alibaba's Qwen3.8 Max: the same model with the same vision input and reasoning, delivered at higher output speed. Alibaba states Fast mode raises tokens per second to about 1.5 to 2 times the standard API, aimed at latency-sensitive uses such as AI coding assistants, multi-step agent reasoning and real-time conversation. Pick it over standard Qwen3.8 Max when response speed matters; it adds no new capabilities.

## Pricing

- Input **$4** / output **$12** per 1M tokens (USD)
- cache read multiplier: 0.125
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.8-max-prime", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.8-max-prime', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.8-max-prime", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.8-max-prime", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.8 Max Prime is listed on SandBase as the Prime, or Fast mode, serving option for Alibaba's Qwen3.8-Max. Alibaba describes Prime mode in Model Studio as a way to get higher output speed for latency-sensitive work: "TPS is increased to 1.5 to 2 times that of the standard API", aimed at "AI coding assistants, multi-step Agent reasoning, real-time conversations." The underlying model is Qwen3.8-Max, the 2.4-trillion-parameter Mixture-of-Experts flagship announced on August 3, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Status | Higher-speed serving option of Qwen3.8-Max; no Qwen-specific official page found |
| Parameters / architecture | Same model as Qwen3.8-Max: sparse MoE, 2.4T total, 95B active |
| Input | Text, images, video (as Qwen3.8-Max) |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |

### Key capabilities

These points come from Model Studio's Prime/Fast mode page and the Qwen3.8-Max model page.

- **Higher output speed.** Model Studio states that Prime mode raises output tokens per second to 1.5 to 2 times the standard API, and is enabled by calling the Prime model ID with no extra parameters.
- **Same model underneath.** The model behind it is Qwen3.8-Max, which Alibaba positions for long-horizon coding and professional work with native vision through "planning, execution, and verification."
- **Billed by tokens like the standard API.** Model Studio says Prime models charge "based on input and output tokens", the same billing method as the standard models.

### When to use it

- Interactive coding assistants where Qwen3.8-Max quality is wanted with less waiting per response.
- Multi-step agent loops where each step's output latency adds up.
- Real-time chat on top of Qwen3.8-Max.
- When latency does not matter, standard Qwen3.8-Max gives the same model at the standard price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.8-max-prime",
    messages=[{"role": "user", "content": "Write a TypeScript function that debounces an async search call and cancels stale requests."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 88 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Rename the variable `tmp` to something descriptive in this line and explain the name in one sentence: tmp = [u for u in users if u.last_login > cutoff]" through Chat Completions, trimmed.

```json
{
  "id": "9f61123f-a310…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.8-max-prime",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\nrecent_users = [u for u in users if u.last_login > cutoff]\n```\n\n`recent_users` clearly indicates that the list contains users who logged in after the…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 204,
    "completion_tokens_details": {
      "reasoning_tokens": 159
    },
    "prompt_tokens": 96,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 300
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $4.00 |
| Output | $12.00 |
| Cached input (read) | $0.50 |
| Cache write, 5-minute | $5.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the same model at standard speed and price
- [Qwen3.8 Max (0902)](/models/alibaba/qwen3.8-max-0902): the pinned September 2026 snapshot of Qwen3.8-Max
- [Qwen4 Max](/models/alibaba/qwen4-max): the newer flagship, which Alibaba says costs about 60% less per task than Qwen3.8-Max

---
Machine-readable: [`catalog/models/alibaba/qwen3.8-max-prime.json`](../../../catalog/models/alibaba/qwen3.8-max-prime.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.8-max-prime
