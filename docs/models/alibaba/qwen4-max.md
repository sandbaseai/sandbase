# Qwen: Qwen4 Max API: pricing, parameters and code examples

`alibaba/qwen4-max` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.666667 input / $5 output per 1M tokens · **Modes:** sync

Qwen4 Max is the flagship of Alibaba's Qwen 4 generation, released in November 2026. It is a multimodal reasoning model that takes text, images and video, with thinking on by default (reasoning_effort sets the depth), tool calling, web search and structured outputs, a 1M-token context and up to 393K output tokens shared by thinking and the answer. Alibaba positions it for coding, office work, frontend design and complex agent tasks, at a lower price than Qwen3.8 Max.

## Pricing

- Input **$1.666667** / output **$5** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen4-max", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen4-max', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen4-max", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen4-max", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen4-Max is the flagship of Alibaba's Qwen4 generation, generally available on November 16, 2026 after a preview that opened on November 11. Alibaba calls it "the most capable model in the Qwen family to date" and "your new AI teammate for work, creativity, and discovery", built for coding, office productivity, frontend design and complex agentic tasks. It is a 2.4-trillion-parameter Mixture-of-Experts model with native image and video understanding and thinking on by default.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | November 16, 2026 (preview from November 11, 2026) |
| Parameters / architecture | Mixture-of-Experts, 2.4T total parameters, 71B active per token |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | On by default (`enable_thinking`); `reasoning_effort` levels `low`, `high` (default), `xhigh`; `minimal` maps to `low`, `medium` to `high`, `max` to `xhigh` |
| Vendor model ID | `qwen4-max` |

### Key capabilities

These points come from Alibaba Group's Qwen4-Max announcement and the Model Studio model page.

- **Fewer active parameters than Qwen3.8-Max.** Alibaba says it activates 71B parameters per token, "25% fewer activated parameters compared to Qwen3.8-Max at the same 2.4T scale", with an upgraded sparse MoE design across attention, residual connections and embeddings.
- **Cheaper per task than its predecessor.** On Alibaba's Work360 benchmark, which covers 721 specialized fields, Alibaba says Qwen4-Max outperforms Qwen3.8-Max overall while using 35% fewer tokens at high reasoning effort and cutting average cost per task by around 60%.
- **Coding.** Alibaba reports that it ranked 6th on Code Arena, a real-world coding leaderboard.
- **Agentic work with tools.** Model Studio lists function calling with parallel tool calls, web search, JSON Object and JSON Schema structured output, prefix completion and explicit and implicit caching. Alibaba says it is "built for the agentic AI era" and "powers sustained, around-the-clock execution."
- **Native vision.** It accepts images and video alongside text and returns text.

### When to use it

- Complex coding and long agentic tasks that need the strongest Qwen model; Model Studio's model guide names `qwen4-max` as the pick when quality is the priority.
- Office and professional work across many specialized fields, where Alibaba reports lower cost per task than Qwen3.8-Max.
- Frontend design and code generation from visual references.
- Multimodal questions over images and video combined with tool use or web search.
- For balanced cost and capability, Model Studio recommends Qwen3.7 Plus as the starting point.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen4-max",
    messages=[{"role": "user", "content": "Plan the refactor of a 2,000-line Flask app into blueprints, listing the files to create and the order of changes."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 10 reasoning tokens at `low` and 52 at `high`. |

### Example response

Real response to "A team of 5 engineers must migrate 40 services; each engineer migrates 2 services per week and every 10 migrated services need 1 extra week of joint testing. In 3 sentences, estimate the total weeks and show the arithmetic." through Chat Completions, trimmed.

```json
{
  "id": "a7afa71e-05c1…",
  "object": "chat.completion",
  "model": "alibaba/qwen4-max",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The team migrates 5 × 2 = 10 services per week, so 40 ÷ 10 = 4 weeks of migration work. Testing adds 40 ÷ 10 = 4 extra weeks (one per batch of 10 services),…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 196,
    "completion_tokens_details": {
      "reasoning_tokens": 91
    },
    "prompt_tokens": 74,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 270
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.666667 |
| Output | $5.00 |
| Cached input (read) | $0.08333335 |
| Cache write, 5-minute | $2.08333375 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the previous flagship at the same 2.4T scale, with more active parameters and a higher cost per task
- [Qwen3.7 Plus](/models/alibaba/qwen3.7-plus): Model Studio's default for general and coding work when cost matters more than peak quality
- [Qwen3.8 Omni Flash](/models/alibaba/qwen3.8-omni-flash): adds audio input for audio and video analysis

---
Machine-readable: [`catalog/models/alibaba/qwen4-max.json`](../../../catalog/models/alibaba/qwen4-max.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen4-max
