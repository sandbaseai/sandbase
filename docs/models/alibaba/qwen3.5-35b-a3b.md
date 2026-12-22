# Qwen: Qwen3.5-35B-A3B API: pricing, parameters and code examples

`alibaba/qwen3.5-35b-a3b` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1625 input / $1.3 output per 1M tokens · **Modes:** sync

Qwen3.5 35B A3B is an open-weight native vision-language model from Alibaba's Qwen3.5 series, released in February 2026, pairing linear attention with a sparse Mixture-of-Experts design that activates about 3 billion of its 35 billion parameters. Alibaba describes its overall performance as comparable to Qwen3.5 27B with higher inference efficiency. It supports thinking mode, tool calling and image and video understanding, and is the open-weight counterpart of the hosted Qwen3.5 Flash.

## Pricing

- Input **$0.1625** / output **$1.3** per 1M tokens (USD)
- cache read multiplier: 1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.5-35b-a3b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.5-35b-a3b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.5-35b-a3b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.5-35b-a3b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.5-35B-A3B is an open-weight native vision-language model from Alibaba's Qwen3.5 series, released in February 2026 under Apache 2.0. It pairs Gated DeltaNet linear attention with a sparse Mixture-of-Experts design that activates about 3 billion of its 35 billion parameters, and Model Studio says its "overall performance is comparable to that of the Qwen3.5-27B" at higher inference efficiency. Qwen names Qwen3.5-Flash as its hosted counterpart.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | February 2026 (Model Studio: February 23, 2026) |
| Status | Hugging Face lists Qwen3.6-35B-A3B as the newer version |
| Parameters / architecture | Sparse MoE, 35B total, 3B active; 256 experts with 8 routed + 1 shared active; hybrid Gated DeltaNet and Gated Attention layers |
| Input | Text, images, video |
| Output | Text |
| Context window | 262,144 tokens |
| Max output | 262,144 tokens per request (`max_tokens`) |
| Thinking | Thinking by default; non-thinking (instruct) mode available |
| Languages | 201 languages and dialects |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3.5-35b-a3b` |

### Key capabilities

These points come from the Qwen3.5-35B-A3B Hugging Face model card and its Model Studio page.

- **Efficient hybrid architecture.** Qwen says Gated Delta Networks with sparse MoE "deliver high-throughput inference with minimal latency and cost overhead."
- **Agents and tool use.** The card reports 81.2 on TAU2-Bench (GPT-5-mini: 69.8) and 67.3 on BFCL-V4 (GPT-5-mini: 55.5).
- **Coding.** 69.2 on SWE-bench Verified and 40.5 on Terminal Bench 2 (GPT-5-mini: 31.9).
- **Unified vision and language.** Qwen says early-fusion training lets Qwen3.5 outperform the Qwen3-VL models on reasoning, coding, agent and visual benchmarks.
- **Wide language coverage.** Support expanded to 201 languages and dialects.

### When to use it

- Self-hosted multimodal agents that need low active-parameter cost.
- Tool-calling and customer-service style agent loops.
- Image and video understanding in a small-footprint open model.
- For managed hosting with 1M context and built-in tools, Qwen points to Qwen3.5-Flash; for newer results, Qwen3.6-35B-A3B (neither on SandBase).

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.5-35b-a3b",
    messages=[{"role": "user", "content": "Call the `get_order_status` tool for order 48213 and explain the result to the customer."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 685 reasoning tokens at `low` and 1,379 at `high`. |

### Example response

Real response to "In one sentence each, translate 'The meeting is moved to Thursday' into Spanish, Indonesian and Swahili." through Chat Completions, trimmed.

```json
{
  "id": "636f5c1a-9ce2…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.5-35b-a3b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Spanish: La reunión se ha trasladado al jueves.\nIndonesian: Rapat telah dipindahkan ke hari Kamis.\nSwahili: Mkutano umehamishwa kwa Alhamisi."
      }
    }
  ],
  "usage": {
    "completion_tokens": 2551,
    "completion_tokens_details": {
      "reasoning_tokens": 2504
    },
    "prompt_tokens": 33,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2584
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.1625 |
| Output | $1.30 |
| Cached input (read) | $0.1625 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.6 27B](/models/alibaba/qwen3.6-27b): a later dense open model with stronger coding scores
- [Qwen3.8 27B](/models/alibaba/qwen3.8-27b): the current Qwen3.8 dense open model
- [Qwen3 VL 30B A3B Instruct](/models/alibaba/qwen3-vl-30b-a3b-instruct): the previous-generation 3B-active vision MoE without thinking mode

---
Machine-readable: [`catalog/models/alibaba/qwen3.5-35b-a3b.json`](../../../catalog/models/alibaba/qwen3.5-35b-a3b.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.5-35b-a3b
