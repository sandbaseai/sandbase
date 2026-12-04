# DeepSeek: DeepSeek V3.2 API: pricing, parameters and code examples

`deepseek/deepseek-v3.2` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.252 input / $0.378 output per 1M tokens · **Modes:** sync

DeepSeek-V3.2 is DeepSeek's open-weight, reasoning-first model released in December 2025 as the official successor to V3.2-Exp. It introduces DeepSeek Sparse Attention to reduce long-context training and inference compute and is DeepSeek's first model to integrate thinking directly into tool use, trained on agent data synthesized across more than 1,800 environments. It supports tool calling in both thinking and non-thinking modes, suiting agents and general reasoning.

## Pricing

- Input **$0.252** / output **$0.378** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v3.2", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v3.2', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v3.2", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v3.2", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V3.2 is DeepSeek's open-weight model released on December 1, 2025 as the official successor to V3.2-Exp, built on the same DeepSeek Sparse Attention structure. DeepSeek describes it and its sibling V3.2-Speciale as "Reasoning-first models built for agents!" and positions V3.2 as a "daily driver at GPT-5 level performance." It was DeepSeek's first model to integrate thinking directly into tool use.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | December 1, 2025 |
| Parameters / architecture | 685B parameters, same structure as DeepSeek-V3.2-Exp with DeepSeek Sparse Attention |
| Input | Text |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Thinking and non-thinking modes, with tool calls supported in both |
| License | MIT (code and weights) |
| Vendor model ID | `deepseek-chat` (non-thinking) and `deepseek-reasoner` (thinking) on DeepSeek's API until July 24, 2026; open weights `deepseek-ai/DeepSeek-V3.2` |

### Key capabilities

These points come from DeepSeek's V3.2 release note and the DeepSeek-V3.2 model card.

- **Thinking inside tool use.** DeepSeek calls it its "first model to integrate thinking directly into tool-use", with a new tool-calling format and a thinking-with-tools mode.
- **Agent training data.** DeepSeek built a pipeline that synthesizes agent data covering "1,800+ environments & 85k+ complex instructions."
- **Sparse attention for long inputs.** DeepSeek Sparse Attention cuts compute while keeping quality, with a design aimed at long-context use.
- **Reasoning and coding.** The model card lists 82.4 on GPQA Diamond, 85 on MMLU-Pro and 70 on SWE-bench Verified, and DeepSeek says it "performs comparably to GPT-5."

### When to use it

- Agents that call tools while reasoning, in thinking or non-thinking mode.
- General reasoning and chat where a 128K-class context is enough.
- Self-hosted deployments of an MIT-licensed open-weight model.
- For a 1M-token context and stronger agent results, DeepSeek's later V4 models are the newer choice.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v3.2",
    messages=[{"role": "user", "content": "Use the provided weather tool to check tomorrow's forecast for Lisbon and suggest what to pack."}],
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
| Reasoning | By default | A short logic puzzle used 265 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A train leaves at 14:35 and the trip takes 2 hours 50 minutes. What time does it arrive? Show the calculation in one line." through Chat Completions, trimmed.

```json
{
  "id": "3533ca2b-f6d8…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v3.2",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**14:35 + 2 hours 50 minutes = 17:25**\n\n**Answer:** 17:25"
      }
    }
  ],
  "usage": {
    "completion_tokens": 24,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 36,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 60
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.252 |
| Output | $0.378 |
| Cached input (read) | $0.0252 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [DeepSeek V3](/models/deepseek/deepseek-chat): the DeepSeek API alias that served V3.2 in non-thinking mode
- [DeepSeek V4 Flash](/models/deepseek/deepseek-v4-flash): the V4 successor with a 1M context and lower long-context cost
- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): the larger V4 model for harder agentic coding

---
Machine-readable: [`catalog/models/deepseek/deepseek-v3.2.json`](../../../catalog/models/deepseek/deepseek-v3.2.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v3.2
