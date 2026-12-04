# Qwen: Qwen3 32B API: pricing, parameters and code examples

`alibaba/qwen3-32b` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.16 input / $0.64 output per 1M tokens · **Modes:** sync

Qwen3 32B is the largest dense model in Alibaba's open-weight Qwen3 family, released in April 2025 with 32.8 billion parameters. One model switches between a thinking mode for complex logic, math and coding and a non-thinking mode for fast general dialogue. Qwen highlights tool integration in both modes, creative writing, role-play, multi-turn conversation and support for more than 100 languages and dialects. It suits text workloads that want a mid-size open model with optional reasoning.

## Pricing

- Input **$0.16** / output **$0.64** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3-32b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3-32b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3-32b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3-32b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3-32B is the largest dense model in Alibaba's open-weight Qwen3 family, released on April 29, 2025 under Apache 2.0 with 32.8 billion parameters. Qwen says one model switches between a thinking mode "for complex logical reasoning, math, and coding" and a non-thinking mode "for efficient, general-purpose dialogue." It is a text-only model with tool use in both modes and support for more than 100 languages and dialects.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | April 29, 2025 |
| Parameters / architecture | 32.8B dense (31.2B non-embedding), 64 layers, GQA with 64 query and 8 key-value heads |
| Input | Text |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 16,384 tokens per request (`max_tokens`) |
| Thinking | Hybrid: `enable_thinking` on by default, can switch to non-thinking per turn |
| Languages | 119 languages and dialects (Qwen3 blog) |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3-32b` |

### Key capabilities

These points come from the Qwen3 blog post and the Qwen3-32B Hugging Face model card.

- **Two modes in one model.** Qwen says thinking mode suits complex logic, math and coding, while non-thinking mode gives "quick, near-instant responses", and the switch enables stable thinking-budget control.
- **Reasoning over earlier Qwen models.** Qwen reports that it surpasses QwQ in thinking mode and Qwen2.5 instruct models in non-thinking mode on math, code generation and logical reasoning; Model Studio says its general capability "markedly exceeds Qwen2.5-32B-Instruct."
- **Conversation quality.** The card highlights creative writing, role-play, multi-turn dialogue and instruction following.
- **Agents and tools.** Qwen says it integrates with external tools "in both thinking and unthinking modes" and added stronger MCP support.
- **Multilingual.** Qwen3 was pre-trained on about 36 trillion tokens covering 119 languages and dialects.

### When to use it

- Text workloads that need optional reasoning in a mid-size open model.
- Chat, creative writing and role-play with a fast non-thinking mode.
- Math and coding questions with thinking turned on.
- Multilingual assistants and translation.
- For image input or newer reasoning results, the Qwen3.5 and later open models are newer options.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3-32b",
    messages=[{"role": "user", "content": "Write a short scene where two characters argue about whether to sell the family bakery."}],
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
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 646 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Solve for x and show one line of working: 3(x - 4) = 2x + 5." through Chat Completions, trimmed.

```json
{
  "id": "7d90ae4c-2f23…",
  "object": "chat.completion",
  "model": "alibaba/qwen3-32b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Distribute the 3 on the left side:  \n3x - 12 = 2x + 5.  \n\nSubtract 2x from both sides:  \nx - 12 = 5.  \n\nAdd 12 to both sides:  \nx = 17.  \n\nCheck by…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 740,
    "completion_tokens_details": {
      "reasoning_tokens": 457
    },
    "prompt_tokens": 35,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 775
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.16 |
| Output | $0.64 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.6 27B](/models/alibaba/qwen3.6-27b): a later dense open model with vision and stronger agentic coding
- [Qwen3 VL 8B Instruct](/models/alibaba/qwen3-vl-8b-instruct): a Qwen3-generation dense model that adds image and video input
- [Qwen3.5-35B-A3B](/models/alibaba/qwen3.5-35b-a3b): a newer open MoE with 3B active parameters and vision

---
Machine-readable: [`catalog/models/alibaba/qwen3-32b.json`](../../../catalog/models/alibaba/qwen3-32b.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3-32b
