# DeepSeek: DeepSeek V4 Flash API: pricing, parameters and code examples

`deepseek/deepseek-v4-flash` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek V4 Flash is an efficiency-optimized Mixture-of-Experts model from DeepSeek with 284B total parameters and 13B activated parameters, supporting a 1M-token context window. It is designed for fast inference and high-throughput workloads, while maintaining strong reasoning and coding performance.

The model includes hybrid attention for efficient long-context processing. Reasoning efforts `high` and `xhigh` are supported; `xhigh` maps to max reasoning. It is well suited for applications such as coding assistants, chat systems, and agent workflows where responsiveness and cost efficiency are important.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4 Flash is the smaller model in DeepSeek's V4 family, a 284B-parameter mixture-of-experts model with 13B active parameters, released as an open-weight preview on April 24, 2026 with a 1M-token context. DeepSeek called it "Your fast, efficient, and economical choice" and said its reasoning "closely approach[es] V4-Pro." On September 10, 2026 DeepSeek retired V4 Flash on its own API and began routing the `deepseek-v4-flash` ID to V4.1 Flash.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | April 24, 2026 (preview); GA revision July 31, 2026 |
| Status | Retired on DeepSeek's API on September 10, 2026; `deepseek-v4-flash` temporarily routes to V4.1 Flash |
| Parameters / architecture | Mixture-of-experts, 284B total, 13B active; hybrid Compressed Sparse Attention and Heavily Compressed Attention |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 384,000 tokens per request (`max_tokens`) |
| Thinking | Non-think, Think High and Think Max modes in the preview; `reasoning_effort` `low`, `high` and `max` from August 13, 2026 |
| License | MIT (code and weights) |
| Vendor model ID | `deepseek-v4-flash` |

### Key capabilities

These points come from DeepSeek's V4 preview announcement, the DeepSeek-V4-Flash model card and DeepSeek's change log.

- **Close to Pro on reasoning and code.** In Max mode the preview card reports 88.1 on GPQA Diamond (V4 Pro: 90.1), 91.6 on LiveCodeBench (93.5) and 79.0 on SWE Verified (80.6).
- **Behind Pro on knowledge and harder agent tasks.** DeepSeek attributes the gap to its smaller size: SimpleQA-Verified 34.1 versus 57.9 and Terminal Bench 2.0 56.9 versus 67.9.
- **Simple agents.** DeepSeek says it "Performs on par with V4-Pro on simple Agent tasks."
- **Reasoning modes matter.** Non-think mode drops sharply on hard reasoning, with HLE falling to 8.1 from 34.8 in Max mode.

### When to use it

- High-throughput chat and coding assistants where cost and speed matter more than peak accuracy.
- Simple agent tasks, where DeepSeek reports parity with V4 Pro.
- Reasoning and coding tasks run in Think High or Think Max mode.
- For new work, DeepSeek's successor is V4.1 Flash, which DeepSeek now serves in place of this model.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4-flash",
    messages=[{"role": "user", "content": "Summarize the main differences between a Python list and a tuple, with one example of each."}],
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
| Reasoning | By default | A short logic puzzle used 130 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Convert 'the quick brown fox jumps over the lazy dog' to title case and count the words. Answer in one line." through Chat Completions, trimmed.

```json
{
  "id": "6e5337d6-ecf8…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The Quick Brown Fox Jumps Over The Lazy Dog | 9 words"
      }
    }
  ],
  "usage": {
    "completion_tokens": 55,
    "completion_tokens_details": {
      "reasoning_tokens": 39
    },
    "prompt_tokens": 108,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 163
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.30 |
| Output | $1.20 |
| Cached input (read) | $0.006 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [DeepSeek V4 Flash 0731](/models/deepseek/deepseek-v4-flash-0731): the July 2026 re-post-trained GA revision with much stronger agent scores
- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): the larger V4 tier, stronger on knowledge and complex agent tasks
- [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash): DeepSeek's successor, which now answers requests to this ID on DeepSeek's API

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4-flash.json`](../../../catalog/models/deepseek/deepseek-v4-flash.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4-flash
