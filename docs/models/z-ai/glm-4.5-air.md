# Z.ai: GLM 4.5 Air API: pricing, parameters and code examples

`z-ai/glm-4.5-air` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 input / $1.1 output per 1M tokens · **Modes:** sync

GLM-4.5-Air is the lightweight member of Z.ai's GLM-4.5 family, a mixture-of-experts model with 106B total and 12B active parameters built as a foundation model for agent-oriented applications. It offers hybrid reasoning, with a thinking mode for complex reasoning and tool use and a non-thinking mode for instant replies, and is tuned for tool calling, web browsing, software engineering and front-end development. Choose GLM-4.5 for more capacity.

## Pricing

- Input **$0.2** / output **$1.1** per 1M tokens (USD)
- cache read multiplier: 0.15

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-4.5-air", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-4.5-air', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-4.5-air", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "z-ai/glm-4.5-air", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `function_calling`
## Details

GLM-4.5-Air is the compact model in Z.ai's GLM-4.5 family, released with GLM-4.5 on July 28, 2025 as an open-weight foundation model for agents. It is a mixture-of-experts model with 106B total and 12B active parameters, and Z.ai says it "delivers competitive results at 59.8" across 12 benchmarks "while maintaining superior efficiency." Like GLM-4.5 it is a hybrid reasoning model with thinking and non-thinking modes.

### Model specs

| Spec | Value |
|---|---|
| Developer | Z.ai |
| Released | July 28, 2025 |
| Parameters / architecture | 106B total, 12B active mixture of experts with Grouped-Query Attention and an MTP layer for speculative decoding |
| Input | Text |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 98,304 tokens per request (`max_tokens`) |
| Thinking | Hybrid: `thinking.type` `enabled` (default, dynamic) or `disabled` |
| Languages | English, Chinese (model card tags) |
| License | MIT (open weights) |
| Vendor model ID | `glm-4.5-air` |

### Key capabilities

These points come from Z.ai's GLM-4.5 announcement, API docs and Hugging Face model card.

- **Efficient agent model.** Z.ai ranks it 6th overall across 12 agentic, reasoning and coding benchmarks with a score of 59.8 (GLM-4.5: 63.2, 3rd).
- **Tool calling.** Z.ai reports 76.4 on BFCL v3 and 77.9 on TAU-bench Retail (GLM-4.5: 77.8 and 79.7).
- **Coding.** Z.ai reports 57.6 on SWE-bench Verified and 30.0 on Terminal-Bench (GLM-4.5: 64.2 and 37.5).
- **Reasoning in thinking mode.** Z.ai reports 89.4 on AIME24 and 81.4 on MMLU Pro.

### When to use it

- Cost-sensitive agents that need tool calling and web browsing.
- Front-end development and coding agents such as Claude Code or Roo Code, where a smaller model is enough.
- Quick replies in non-thinking mode, with thinking enabled for harder reasoning or tool use.
- For more capacity in the same generation Z.ai offers GLM-4.5; for current work, GLM-5.3-Flash is Z.ai's newer low-cost model with 1M context and vision.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="z-ai/glm-4.5-air",
    messages=[{"role": "user", "content": "Write a JSON tool definition for a get_weather function that takes a city name and an optional unit."}],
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
| Image input | No | Text-only model. |
| Reasoning | By default | The reasoning text comes back in `message.reasoning_content`, separate from `content`. `reasoning_tokens` in `usage` reports 0, so count it from the text if you need it. |

### Example response

Real response to "Convert 72 degrees Fahrenheit to Celsius and show the formula in one line." through Chat Completions, trimmed.

```json
{
  "id": "3a1a1470-8dba…",
  "object": "chat.completion",
  "model": "z-ai/glm-4.5-air",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "To convert 72 degrees Fahrenheit to Celsius, use the formula:  \n\\[ C = \\frac{(F - 32) \\times 5}{9} \\]  \nSubstituting \\( F = 72 \\):  \n\\[ C = \\frac{(72 - 32)…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1822,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 20,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 4
    },
    "total_tokens": 1842
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.20 |
| Output | $1.10 |
| Cached input (read) | $0.03 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GLM 5.3 Flash](/models/z-ai/glm-5.3-flash): newer low-cost Z.ai model with vision and 1M context
- [GLM 5.2](/models/z-ai/glm-5.2): much larger 1M-context flagship for long-horizon coding

---
Machine-readable: [`catalog/models/z-ai/glm-4.5-air.json`](../../../catalog/models/z-ai/glm-4.5-air.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-4.5-air
