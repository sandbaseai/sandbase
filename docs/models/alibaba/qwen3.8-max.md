# Qwen: Qwen3.8 Max API: pricing, parameters and code examples

`alibaba/qwen3.8-max` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $6 output per 1M tokens · **Modes:** sync

Qwen3.8 Max is Alibaba's flagship Qwen3.8 model, a 2.4-trillion-parameter Mixture-of-Experts reasoning model with native vision understanding, released in August 2026. Alibaba positions it for long-horizon coding and office work, from multi-day autonomous development to professional legal, financial and design tasks, with vision used across planning, execution and verification. Model Studio recommends it when the strongest reasoning in the Qwen lineup is needed.

## Pricing

- Input **$2** / output **$6** per 1M tokens (USD)
- cache read multiplier: 0.125
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.8-max", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.8-max', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.8-max", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.8-max", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.8-Max is Alibaba's Qwen3.8 flagship, announced on August 3, 2026: a 2.4-trillion-parameter sparse Mixture-of-Experts model with native visual understanding. Alibaba called it "the most powerful model in its Qwen series to date" at launch and positions it for "coding, real-life work, research, and long-horizon tasks", including multi-day autonomous development and professional legal, financial and design work. Its open-weight base is Qwen3.8-2.4T-A95B; the hosted model adds vision input, a non-thinking mode and built-in tools.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | August 3, 2026 |
| Status | Listed by Model Studio under older models since Qwen4-Max; still available |
| Parameters / architecture | Sparse Mixture-of-Experts with hybrid attention, 2.4T total parameters, 95B active |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Thinking and non-thinking modes; chain of thought up to 262,144 tokens |
| Vendor model ID | `qwen3.8-max` |

### Key capabilities

These points come from Alibaba Cloud's Qwen3.8-Max press release, the Model Studio model page and the Qwen3.8-2.4T-A95B model card.

- **Long-horizon autonomous coding.** Model Studio says it can "autonomously code for over ten days to deliver complete projects", and Alibaba reports that in internal testing it ran a real software engineering project over a 16-day period. On the open-weight card, Qwen3.8-Max scores 86.6 on Terminal Bench 2.1 (Claude Opus 4.8: 84.6) and 67.7 on SWE-bench Pro (Qwen3.7-Max: 60.6).
- **Professional and office work.** Alibaba says it handles "hundreds of professional tasks across law, finance, design, and more" in one conversation. It scores 74.8 on Qwen's in-house CoWorkBench (Claude Opus 4.8: 72.3).
- **Vision across the whole task.** Native visual understanding "runs through the entire planning, execution, and verification pipeline", including ultra-long documents and long videos. Alibaba reports second place in Vision Arena and fifth in Text Arena at launch.
- **Research and reasoning.** The model card reports 93.0 on PaperBench (Claude Opus 4.8: 80.3) and 92.6 on GPQA Diamond.
- **Efficiency of a sparse design.** Alibaba says it "activates just 95 billion parameters" of 2.4 trillion, with a hybrid attention mechanism built on Qwen3.5.

### When to use it

- Multi-day or multi-step coding projects where the agent plans, runs and verifies its own work.
- Professional deliverables in law, finance or design that need text and visual reasoning together.
- Analysis of very long documents or long videos within a 1M-token context.
- Workloads validated on Qwen3.8-Max that should not change behavior.
- Model Studio now lists Qwen3.8-Max under older models; for new work at the top tier, Qwen4-Max is Alibaba's current flagship at a lower cost per task.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.8-max",
    messages=[{"role": "user", "content": "Read this contract clause and list the obligations it places on the supplier, with deadlines."}],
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
| Reasoning | By default | A short logic puzzle used 116 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "An office lease starts March 1, 2026, runs 36 months, and has a 3% rent increase on each anniversary. Starting rent is $4,000 per month. In 2-3 sentences, give the monthly rent in the final year and the date the lease ends." through Chat Completions, trimmed.

```json
{
  "id": "3dcb3f70-f99b…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.8-max",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The final year (March 1, 2028 through February 28, 2029) carries a monthly rent of $4,243.60, calculated as $4,000 × 1.03² after two anniversary increases. The…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 484,
    "completion_tokens_details": {
      "reasoning_tokens": 401
    },
    "prompt_tokens": 76,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 560
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $6.00 |
| Cached input (read) | $0.25 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen4 Max](/models/alibaba/qwen4-max): the newer flagship, 71B active parameters and about 60% lower cost per task by Alibaba's measure
- [Qwen3.8 Max (0902)](/models/alibaba/qwen3.8-max-0902): the September 2, 2026 snapshot with stronger coding and agent orchestration, pinned to one version
- [Qwen3.8 2.4T A95B](/models/alibaba/qwen3.8-2.4t-a95b): the open-weight, text-only base of this model with thinking always on

---
Machine-readable: [`catalog/models/alibaba/qwen3.8-max.json`](../../../catalog/models/alibaba/qwen3.8-max.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.8-max
