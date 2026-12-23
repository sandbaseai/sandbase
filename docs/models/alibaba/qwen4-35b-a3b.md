# Qwen: Qwen4-35B-A3B API: pricing, parameters and code examples

`alibaba/qwen4-35b-a3b` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 input / $0.36 output per 1M tokens · **Modes:** sync

Qwen4 35B A3B is the first open-weight model of Alibaba's Qwen4 generation, released in December 2026 on the same architecture as Qwen4 Max. It is a sparse Mixture-of-Experts model that activates about 3 billion of its 35 billion parameters, combining linear and sparse attention for a native 1M-token context. It takes text, images and video, supports thinking, tool calling and structured outputs, and is aimed at coding, tool-driven agents and long-running knowledge work at low cost.

## Pricing

- Input **$0.06** / output **$0.36** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen4-35b-a3b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen4-35b-a3b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen4-35b-a3b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen4-35b-a3b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen4-35B-A3B is the first open-weight model in Alibaba's Qwen4 series, released on December 4, 2026. It is built on the same architecture and training techniques as Qwen4-Max, scaled down to a sparse Mixture-of-Experts model with 3B active parameters, and is served by Alibaba as `qwen4-35b-a3b`.
### Model specs
| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | December 4, 2026 |
| Parameters / architecture | Mixture-of-Experts, 35B total, 3B active per token; hybrid Gated DeltaNet linear attention and Qwen Sparse Attention |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Open weights | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| Vendor model ID | `qwen4-35b-a3b` |
### Key capabilities
These points come from the Qwen team's model card.
- **Long context at low cost.** The hybrid linear and sparse attention design gives a native 1M-token context with a much smaller cache footprint.
- **Long-horizon agentic work.** Qwen says the Qwen4 series was trained for sustained, multi-step work tasks and visual or creative coding such as frontend and game development.
- **Token efficiency.** Qwen reports fewer interaction rounds per task and more concise thinking at every effort level.
- **Native vision.** It accepts images and video alongside text and returns text.
### When to use it
- High-volume coding, tool-calling and agent workloads where cost matters more than peak quality.
- Long-document and long-context tasks up to 1M tokens.
- For the strongest Qwen4 model, use [Qwen4 Max](/models/alibaba/qwen4-max).
### Call it
The model works on Chat Completions (`/v1/chat/completions`).
```python
from openai import OpenAI
client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")
resp = client.chat.completions.create(
    model="alibaba/qwen4-35b-a3b",
    messages=[{"role": "user", "content": "Write a Python function that merges overlapping intervals, with three test cases."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```
Leave room in `max_tokens` for reasoning tokens.
### What works on SandBase
Checked with real calls through SandBase on December 23, 2026.
| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 29 reasoning tokens at `low` and 153 at `high`. |
### Example response
Real response to "A team of 5 engineers must migrate 40 services; each engineer migrates 2 services per week and every 10 migrated services need 1 extra week of joint testing. In 3 sentences, estimate the total weeks and show the arithmetic." through Chat Completions, trimmed.
```json
{
  "id": "00978c58-dbf…",
  "object": "chat.completion",
  "model": "alibaba/qwen4-35b-a3b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Migration work takes 4 weeks, since 5 engineers × 2 services/week = 10 services per week and 40 services ÷ 10 per week = 4 weeks. Joint testing adds 4 more weeks,…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 344,
    "completion_tokens_details": {
      "reasoning_tokens": 246
    },
    "prompt_tokens": 74,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 418
  }
}
```
### Pricing
| Tokens | Price per 1M |
|---|---|
| Input | $0.06 |
| Output | $0.36 |
| Cached input (read) | $0.003 |
| Cache write, 5-minute | $0.075 |
Reasoning tokens are part of the output count and are billed at the output price.
### Related models
- [Qwen4 Max](/models/alibaba/qwen4-max): the Qwen4 flagship on the same architecture
- [Qwen3.5 35B A3B](/models/alibaba/qwen3.5-35b-a3b): the previous open-weight model at this size

---
Machine-readable: [`catalog/models/alibaba/qwen4-35b-a3b.json`](../../../catalog/models/alibaba/qwen4-35b-a3b.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen4-35b-a3b
