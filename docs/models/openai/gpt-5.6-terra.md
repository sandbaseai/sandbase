# OpenAI: GPT-5.6 Terra API: pricing, parameters and code examples

`openai/gpt-5.6-terra` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $12 output per 1M tokens · **Modes:** sync

GPT-5.6 Terra is the middle tier of OpenAI's GPT-5.6 reasoning family, with text and image input, and is described by OpenAI as a balanced model for everyday work; it roughly corresponds to the mini tier of earlier GPT-5 families. It suits day-to-day coding, analysis and agentic tasks that need solid reasoning without flagship-level depth. Choose GPT-5.6 Sol for the most demanding work, GPT-5.6 Luna for the highest-volume tasks, or Terra Pro for hard individual requests.

## Pricing

- Input **$2** / output **$12** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.6-terra", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.6-terra', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.6-terra", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.6-terra", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.6 Terra is the middle tier of OpenAI's GPT-5.6 family, generally available from July 9, 2026 between the flagship GPT-5.6 Sol and the low-cost GPT-5.6 Luna. OpenAI calls it "a balanced model for everyday work" with "performance competitive with GPT-5.5", and its model docs say it "roughly corresponds to the mini model tier used in earlier GPT-5 families." OpenAI cut Terra's price by 20% on July 30, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | July 9, 2026 |
| Status | Succeeded by GPT-6.1 Terra |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | February 16, 2026 |
| Thinking | `reasoning.effort`: `none`, `low`, `medium` (default), `high`, `xhigh`, `max`; `standard` and `pro` reasoning modes in the Responses API |
| Vendor model ID | `gpt-5.6-terra` |

### Key capabilities

These points come from OpenAI's GPT-5.6 announcement, its July 30 pricing update and the GPT-5.6 Terra model page.

- **Close to GPT-5.5 at lower cost.** OpenAI positions Terra as competitive with GPT-5.5 and quotes Notion reporting "comparable quality to GPT-5.5 at half the cost per task and in 60% less time."
- **Coding.** OpenAI reports 63.4% on SWE-Bench Pro (GPT-5.5: 59.4%, GPT-5.6 Sol: 64.6%) and 87.4% on Terminal-Bench 2.1 (GPT-5.5: 85.6%).
- **Knowledge work and long context.** OpenAI reports a GDPval-AA v2 Elo of 1593 (GPT-5.5: 1493.7) and 72.5% on MRCR v2 at 512K to 1M tokens, far above GPT-5.6 Luna's 41.3%.
- **Agentic self-improvement evals near Sol.** On OpenAI's Research Debugging eval Terra scores 67.8%, close to Sol's 68.3% and above GPT-5.5's 50%.

### When to use it

- Everyday coding, analysis and agentic tasks where OpenAI says Terra balances intelligence and cost.
- Long-document work that needs stronger long-context recall than Luna.
- Replacing GPT-5.5 in cost-sensitive pipelines, per OpenAI's positioning.
- OpenAI has since released GPT-6.1 Terra as the newer Terra model; consider it for new work.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.6-terra",
    messages=[{"role": "user", "content": "Summarize this pull request description into a three-bullet changelog entry."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 14 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Sort these support tickets into priority P1, P2 or P3 and give a one-line reason each: 1) Checkout page returns error 500 for all users. 2) Typo on the About page. 3) Password reset emails arrive 20 minutes late." through Chat Completions, trimmed.

```json
{
  "id": "47e5ea0c-0601…",
  "object": "chat.completion",
  "model": "openai/gpt-5.6-terra",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. **P1** — Checkout page returns error 500 for all users: core revenue-critical functionality is completely unavailable.  \n2. **P3** — Typo on the About page:…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 85,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 63,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 148
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $12.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.1 Terra](/models/openai/gpt-6.1-terra): the newer Terra model from the GPT-6.1 family
- [GPT-5.6 Sol](/models/openai/gpt-5.6-sol): the GPT-5.6 flagship for the most demanding work
- [GPT-5.6 Terra Pro](/models/openai/gpt-5.6-terra-pro): the same Terra model in pro reasoning mode

---
Machine-readable: [`catalog/models/openai/gpt-5.6-terra.json`](../../../catalog/models/openai/gpt-5.6-terra.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.6-terra
