# Anthropic: Claude Haiku 5.5 API: pricing, parameters and code examples

`anthropic/claude-haiku-5.5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0.5 output per 1M tokens · **Modes:** sync

Claude Haiku 5.5 is Anthropic's small, fast model for high-volume, cost-sensitive work such as summarization, classification, compaction, subagents, and browser use. It succeeds Claude Haiku 4.5 with stronger coding, computer use, and knowledge work, adds an adjustable effort setting, and accepts text, image, and file input with a 1M-token context window.

## Pricing

- Input **$0.1** / output **$0.5** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-haiku-5.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-haiku-5.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-haiku-5.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-haiku-5.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Haiku 5.5 is Anthropic's small, fast model in the Claude 5.5 family, released on October 7, 2026 as the successor to Claude Haiku 4.5. Anthropic calls it "the cheapest, fastest, and most capable small model we've ever released" and says it is "designed for high-volume, cost-sensitive tasks." It is the first Haiku model with an adjustable effort setting.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | October 7, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, on by default; default effort `medium`; levels `low` through `max` |
| Vendor model ID | `claude-haiku-5-5` |
| Retirement | Not sooner than October 7, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Haiku 5.5 model docs.

- **Large jump over Haiku 4.5.** Anthropic reports 39.2% on Terminal-Bench 4.0 (Haiku 4.5: 0.0%) and 45.9% on Humanity's Last Exam without tools (Haiku 4.5: 10.2%).
- **Computer and browser use.** 72.4% on the OSWorld 2.1 offline subset, against 15.7% for Haiku 4.5. Anthropic says its speed suits live customer support and browser use.
- **Lower cost.** Anthropic says it costs around 75% less to run than Haiku 4.5 on average. Prompts up to 100K tokens are billed at $0.10 / $0.50 per million input / output tokens, and longer prompts at a higher rate.
- **Effort control.** As the first Haiku with `effort`, it lets you trade cost against quality per request; the default is `medium`.
- **Bigger window.** 1M-token context and 128K output, up from 200K / 64K on Haiku 4.5. Anthropic notes its tokenizer counts the same text as about 30% more tokens than Haiku 4.5.

### When to use it

- Summaries, context compaction, database queries and classification at high volume.
- Subagent work under Opus 5.5 or Sonnet 5.5 on coding tasks.
- Latency-sensitive routing, extraction and live customer support.
- For work that needs deeper reasoning, Claude Sonnet 5.5 scores higher on every benchmark Anthropic lists.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-haiku-5.5",
    messages=[{"role": "user", "content": "Classify this support ticket as billing, bug, or feature request: 'I was charged twice this month.'"}],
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
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 26 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions is accepted. |

### Example response

Real response to "Label each ticket as billing, bug, or feature_request and reply with one label per line: 1) 'The export button does nothing.' 2) 'Please add dark mode.' 3) 'I was charged twice in November.'" through Chat Completions, trimmed.

```json
{
  "id": "f0488f38-cd07…",
  "object": "chat.completion",
  "model": "anthropic/claude-haiku-5.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "bug\nfeature_request\nbilling"
      }
    }
  ],
  "usage": {
    "completion_tokens": 12,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 78,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 90
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.10 |
| Output | $0.50 |
| Cached input (read) | $0.01 |
| Cache write, 5-minute | $0.125 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Haiku 4.5](/models/anthropic/claude-haiku-4.5): the previous Haiku, with a 200K window and no effort setting
- [Claude Sonnet 5.5](/models/anthropic/claude-sonnet-5.5): more capable on coding and reasoning, at 20 times the base input price

---
Machine-readable: [`catalog/models/anthropic/claude-haiku-5.5.json`](../../../catalog/models/anthropic/claude-haiku-5.5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-haiku-5.5
