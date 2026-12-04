# Anthropic: Claude Fable 5 API: pricing, parameters and code examples

`anthropic/claude-fable-5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $10 input / $50 output per 1M tokens · **Modes:** sync

Claude Fable 5 is a Mythos-class model from Anthropic, built for autonomous knowledge work and coding. It supports text, image, and file inputs with text output, with reasoning support and a 1M-token context window. It is suited for long-running, complex, and asynchronous tasks that previously required frequent human check-ins.

It is particularly strong at end-to-end work that would otherwise take a person hours, days, or weeks - taking on problems that are long-running, ambiguous, or highly multi-step. It executes well-scoped tasks with few mistakes, automatically self-correcting through verification loops, and ships with robust safeguards.

## Pricing

- Input **$10** / output **$50** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-fable-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-fable-5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-fable-5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-fable-5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Fable 5 is the first Fable model from Anthropic, released on June 9, 2026 and now a legacy model replaced by Claude Fable 5.2. Anthropic introduced it as "a Mythos-class model that we've made safe for general use" and said its capabilities "exceed those of any model we've ever made generally available." It is the same underlying model as Claude Mythos 5, with safeguards that route some cyber queries to Claude Opus 4.8.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | June 9, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Fable 5.2 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | January 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, always on; default effort `high`; levels `low` through `max` |
| Vendor model ID | `claude-fable-5` |
| Retirement | Not sooner than June 9, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Fable 5 model docs.

- **Long, complex tasks.** Anthropic says "the longer and more complex the task, the larger Fable 5's lead over our other models", and that it works autonomously for longer than any earlier Claude model.
- **Large codebase migrations.** Anthropic cites Stripe, where Fable 5 ran a codebase-wide migration in a 50-million-line Ruby codebase in a day.
- **Vision.** Anthropic called it its new state-of-the-art model for vision, able to extract precise numbers from scientific figures and to finish Pokémon FireRed with a vision-only harness.
- **Memory over long runs.** Anthropic says it stays focused across millions of tokens and improves using its own notes; file-based memory raised its Slay the Spire performance three times more than for Opus 4.8.

### When to use it

- Existing Fable 5 integrations not yet moved to a newer Fable.
- Long-horizon agentic coding and large refactors.
- Vision-heavy analysis such as reading detailed charts and figures.
- For new work, Anthropic recommends Claude Fable 5.2, which is cheaper and has a newer knowledge cutoff.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-fable-5",
    messages=[{"role": "user", "content": "Read this chart description and extract the exact value for each year into a table."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 30 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "A line chart shows revenue of 12, 15, 19 and 26 million dollars for 2022 to 2025. In two lines, give the compound annual growth rate over the period and the year with the largest jump." through Chat Completions, trimmed.

```json
{
  "id": "409c2ea6-851b…",
  "object": "chat.completion",
  "model": "anthropic/claude-fable-5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**CAGR:** about 29.4% per year — (26/12)^(1/3) − 1 over the three-year span from 2022 to 2025.\n**Largest jump:** 2025, up $7M from 19 to 26 (≈37%), the biggest…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 257,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 71,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 328
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $10.00 |
| Output | $50.00 |
| Cached input (read) | $1.00 |
| Cache write, 5-minute | $12.50 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Fable 5.1](/models/anthropic/claude-fable-5.1): the next Fable, with stronger agentic coding and cache reads at $0.25 instead of $1 per million tokens
- [Claude Fable 5.2](/models/anthropic/claude-fable-5.2): the current Fable at $8 / $40
- [Claude Opus 4.8](/models/anthropic/claude-opus-4.8): the model that answers Fable 5 queries blocked by its cyber safeguards

---
Machine-readable: [`catalog/models/anthropic/claude-fable-5.json`](../../../catalog/models/anthropic/claude-fable-5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-fable-5
