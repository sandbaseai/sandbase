# Anthropic: Claude Sonnet 5 API: pricing, parameters and code examples

`anthropic/claude-sonnet-5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

Claude Sonnet 5 is a Sonnet-class model for high-quality coding, agentic workflows, reasoning, vision, structured outputs, and tool use.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-sonnet-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-sonnet-5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-sonnet-5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-sonnet-5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Sonnet 5 is the first Sonnet model of the Claude 5 generation, released on June 30, 2026 as the successor to Claude Sonnet 4.6 and now a legacy model replaced by Claude Sonnet 5.5. Anthropic says it "is built to be the most agentic Sonnet model yet" and that its "performance is close to that of Opus 4.8, but at lower prices."

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | June 30, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Sonnet 5.5 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | January 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, on by default (can be disabled); default effort `high`; levels `low` through `max` |
| Vendor model ID | `claude-sonnet-5` |
| Retirement | Not sooner than June 30, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Sonnet 5 model docs.

- **Agentic execution.** Anthropic says it can make plans, use tools like browsers and terminals, and run autonomously at a level that previously required larger models; testers reported it finishing tasks where earlier Sonnet models stopped short.
- **Near Opus 4.8 at lower cost.** On BrowseComp and OSWorld-Verified, Anthropic says Sonnet 5 is a strict improvement over Sonnet 4.6 at every effort level and at higher effort can match Opus 4.8 on some tasks.
- **Price.** $2 / $10 per million input / output tokens; Anthropic made this introductory price permanent.
- **Safer agentic behavior.** Anthropic's assessments found a lower rate of undesirable behaviors than Sonnet 4.6 and much lower cybersecurity capability than its Opus models.

### When to use it

- Multi-step software engineering, debugging and code review at Sonnet prices.
- Business automations that span several tools, such as CRM updates followed by emails.
- Computer-use agents running form-based workflows.
- For new work, Anthropic recommends Claude Sonnet 5.5, which costs the same per input and output token.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-sonnet-5",
    messages=[{"role": "user", "content": "Write a failing test that reproduces this bug, then the fix: a function that splits a CSV line breaks on quoted commas."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 26 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to 'In Python, `'a,"b,c",d'.split(',')` gives four fields instead of three. Give a one-line fix using the standard library and say why it works in one sentence.' through Chat Completions, trimmed.

```json
{
  "id": "bc4a9e4e-e64c…",
  "object": "chat.completion",
  "model": "anthropic/claude-sonnet-5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\nfields = next(csv.reader(['a,\"b,c\",d']))\n# ['a', 'b,c', 'd']\n```\n\nIt works because `csv.reader` implements RFC 4180 parsing, tracking quote state so…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 212,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 61,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 273
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $2.50 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Sonnet 5.5](/models/anthropic/claude-sonnet-5.5): the successor Sonnet at the same base price, with cheaper cache reads
- [Claude Sonnet 4.6](/models/anthropic/claude-sonnet-4.6): the previous Sonnet at $3 / $15
- [Claude Opus 4.8](/models/anthropic/claude-opus-4.8): the Opus model Anthropic compares it to, at $5 / $25

---
Machine-readable: [`catalog/models/anthropic/claude-sonnet-5.json`](../../../catalog/models/anthropic/claude-sonnet-5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-sonnet-5
