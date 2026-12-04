# OpenAI: GPT-6.2 Sol API: pricing, parameters and code examples

`openai/gpt-6.2-sol` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

GPT-6.2 Sol is OpenAI's upgrade to GPT-6.1 Sol, positioned below the flagship GPT-6.2 Astra in the GPT-6.2 series, with text, image and file input and a context window of about 1M tokens. It is an efficient, versatile reasoning model for everyday professional work, coding and agentic tasks at scale. Choose GPT-6.2 Astra when a task needs the deepest reasoning, or the Sol Pro variant for harder single requests.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6.2-sol", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.2-sol', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.2-sol", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.2-sol", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.2 Sol is the faster, lower-cost model in OpenAI's GPT-6.2 series, released in the API on November 17, 2026 alongside GPT-6.2 Astra and replacing GPT-6.1 Sol at the same price. OpenAI calls it "our go-to model for everyday work, from coding to powering agents at scale" and says it "combines speed and lower cost with the ability to work through tasks that take several steps."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | November 17, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2026 |
| Thinking | Reasoning model; the API rejects `reasoning_effort` set to `none`. OpenAI's benchmarks are reported up to `max` effort. |
| Vendor model ID | `gpt-6.2-sol` |

### Key capabilities

These points come from OpenAI's GPT-6.2 announcement, the API release notes and the model docs page.

- **Near-Astra coding at lower cost.** OpenAI says that on Cognition's FrontierCode 2.0, GPT-6.2 Sol comes within 0.5 points of GPT-6.2 Astra at about one-fifth of the cost, both at `max` effort.
- **Upgrade over GPT-6.1 Sol.** On OpenAI's internal GDPval v2 evaluation of professional work, OpenAI reports a 5.3-point gain over GPT-6.1 Sol, and says the 6.2 models get "better results on demanding tasks with fewer output tokens."
- **Beats the previous flagship in one domain.** OpenAI says GPT-6.2 Sol outperforms GPT-6 Astra on LifeVal at about one-seventh of the cost.
- **Full agent tool set.** In the Responses API it supports web search, file search, code interpreter, hosted shell, `apply_patch`, skills, computer use, MCP and tool search, plus function calling and structured outputs.

### When to use it

- Everyday coding, analysis and writing where you want most of Astra's quality at a quarter of its per-token price.
- Agents that run at scale and need several steps of tool use per task.
- Migrating from GPT-6.1 Sol: OpenAI kept the same token prices.
- For the hardest projects, OpenAI positions GPT-6.2 Astra as its frontier model; GPT-6.2 Sol Pro gives Sol more work per request on hard single tasks.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.2-sol",
    messages=[{"role": "user", "content": "Write a SQL query that returns the top 5 customers by total order value in the last 30 days from tables customers(id, name) and orders(id, customer_id, total, created_at)."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Not visible | `reasoning_effort` is accepted, but `reasoning_tokens` was 0 on every call, including a harder math question at `high`, and no reasoning text is returned. |

### Example response

Real response to "This SQL is meant to count orders per customer but returns a single row: SELECT customer_id, COUNT(*) FROM orders; Give the corrected query and explain the fix in one sentence." through Chat Completions, trimmed.

```json
{
  "id": "618d0ea3-2974…",
  "object": "chat.completion",
  "model": "openai/gpt-6.2-sol",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```sql\nSELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id;\n```\n\n`GROUP BY customer_id` makes `COUNT(*)` count orders separately for…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 51,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 42,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 93
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.10 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.2 Astra](/models/openai/gpt-6.2-astra): the frontier model of the same series, priced at $8 vs $2 per 1M input tokens, for the hardest projects
- [GPT-6.1 Sol](/models/openai/gpt-6.1-sol): the previous Sol model at the same price, with an April 30, 2026 knowledge cutoff
- [GPT-6.2 Sol Pro](/models/openai/gpt-6.2-sol-pro): the same Sol model in pro mode, for difficult single requests

---
Machine-readable: [`catalog/models/openai/gpt-6.2-sol.json`](../../../catalog/models/openai/gpt-6.2-sol.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.2-sol
