# Qwen: Qwen3.8 2.4T A95B API: pricing, parameters and code examples

`alibaba/qwen3.8-2.4t-a95b` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $6 output per 1M tokens · **Modes:** sync

Qwen3.8 2.4T A95B is the open-weight release of Alibaba's Qwen3.8 Max-class model, a sparse Mixture-of-Experts with 2.4 trillion total and about 95 billion active parameters, published in August 2026 as the first Qwen-Max-class open model. It targets coding, professional work, research and long-horizon agentic tasks, with tunable reasoning depth. Alibaba's hosted Qwen3.8 Max builds on it and adds vision input, a non-thinking mode and official built-in tools.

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
  -d '{"model": "alibaba/qwen3.8-2.4t-a95b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.8-2.4t-a95b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.8-2.4t-a95b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.8-2.4t-a95b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.8-2.4T-A95B is the open-weight release of Alibaba's Qwen3.8-Max, published in August 2026 and described by Qwen as bringing "a Qwen-Max-class model to open release." It is a text-only sparse Mixture-of-Experts model with 2.4 trillion total and 95 billion active parameters, built on the Qwen3.5 architecture, with thinking always on and three `reasoning_effort` levels. Qwen calls Qwen3.8 "the most capable generation in the Qwen open-model family to date."

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | August 12, 2026 (Model Studio); weights on Hugging Face in August 2026 |
| Parameters / architecture | Sparse MoE, 2.4T total, 95B active; 92 layers mixing Gated DeltaNet linear attention and Gated Attention; 512 experts, 10 routed + 1 shared active |
| Input | Text |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 52,429 tokens per request (`max_tokens`) |
| Thinking | Always on, cannot be disabled; `reasoning_effort` `xhigh` (default), `medium`, `low`; `preserve_thinking` on by default |
| License | Qwen3.8-Max license (custom) |
| Vendor model ID | `qwen3.8-2.4t-a95b` (Hugging Face: `Qwen/Qwen3.8-2.4T-A95B`) |

### Key capabilities

These points come from the Qwen3.8-2.4T-A95B Hugging Face model card and its Model Studio page.

- **Max-class weights you can run yourself.** The card describes 2.4T parameters with 95B activated, BF16 safetensors and serving through SGLang, vLLM or TokenSpeed. Native context is 262,144 tokens, extensible to about 1M.
- **Coding agents.** The card reports 86.6 on Terminal Bench 2.1 (Claude Opus 4.8: 84.6) and 73.5 on FrontierSWE (Opus 4.8: 70.0), mostly with the Claude Code harness.
- **Research and instruction following.** It scores 93.0 on PaperBench (GPT 5.6 Sol max: 90.5) and 82.8 on IFBench (Qwen3.7-Max: 79.1).
- **Tunable reasoning depth.** `reasoning_effort` trades accuracy against speed and cost; every response starts with a thinking block, and the card budgets 262,144 tokens for reasoning plus 131,072 for the answer.
- **Text only.** Qwen states that "multimodal inputs are not supported, and thinking cannot be disabled"; the hosted Qwen3.8-Max adds vision, a non-thinking mode and built-in tools.

### When to use it

- Teams that need Max-class quality on their own infrastructure or under the open-weight license.
- Long-horizon coding and research agents on text input.
- Workloads where you want to set reasoning depth per request with `reasoning_effort`.
- For image or video input, or a non-thinking mode, Qwen points to the hosted Qwen3.8-Max.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.8-2.4t-a95b",
    messages=[{"role": "user", "content": "Explain why this recursive Fibonacci function is slow and rewrite it to run in linear time."}],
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
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 112 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A dataset has 1.2 million rows; deduplication removes 7.5% and filtering then removes a further 20% of what remains. In 2 sentences, give the final row count and show the calculation." through Chat Completions, trimmed.

```json
{
  "id": "203b7573-d3f8…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.8-2.4t-a95b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The final row count is 888,000.  \nCalculation: 1,200,000 × (1 − 0.075) × (1 − 0.20) = 1,200,000 × 0.925 × 0.80 = 888,000."
      }
    }
  ],
  "usage": {
    "completion_tokens": 299,
    "completion_tokens_details": {
      "reasoning_tokens": 213
    },
    "prompt_tokens": 109,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 408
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

- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the hosted version, adding vision input, a non-thinking mode and built-in tools
- [Qwen3.8 27B](/models/alibaba/qwen3.8-27b): a 27B dense Qwen3.8 open model with vision, far cheaper to deploy
- [Qwen4 Max](/models/alibaba/qwen4-max): the newer hosted flagship at the same 2.4T scale

---
Machine-readable: [`catalog/models/alibaba/qwen3.8-2.4t-a95b.json`](../../../catalog/models/alibaba/qwen3.8-2.4t-a95b.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.8-2.4t-a95b
