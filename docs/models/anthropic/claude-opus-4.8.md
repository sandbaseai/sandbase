# Anthropic: Claude Opus 4.8 API: pricing, parameters and code examples

`anthropic/claude-opus-4.8` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $5 input / $25 output per 1M tokens · **Modes:** sync

Claude Opus 4.8 is Anthropic's most capable generally available model in the Opus family. It supports text, image, and file inputs with text output, with reasoning support and a 1M-token context window. It is suited for highly autonomous agents, long-horizon agentic work, knowledge work, and memory-driven tasks where coherence over extended sessions matters.

It is particularly strong on multi-step reasoning, complex coding, and end-to-end project orchestration - large codebases, multi-stage debugging, and long-running asynchronous agent pipelines. Beyond coding, it handles knowledge work such as drafting documents, building presentations, and analyzing data, maintaining quality across very long outputs.

## Pricing

- Input **$5** / output **$25** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-opus-4.8", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-opus-4.8', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-opus-4.8", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-opus-4.8", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Opus 4.8 is the last model of Anthropic's Opus 4 series, released on May 28, 2026 as the successor to Claude Opus 4.7 and now a legacy model replaced by Claude Opus 5.5. Anthropic says it "builds on Opus 4.7 with improvements across benchmarks, and is a more effective collaborator", and describes it as "a modest but tangible improvement on its predecessor."

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | May 28, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Opus 5.5 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | January 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking (off unless requested); default effort `high`; levels `low`, `medium`, `high`, `xhigh`, `max` |
| Vendor model ID | `claude-opus-4-8` |
| Retirement | Not sooner than May 28, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Opus 4.8 model docs.

- **Sharper judgment in agentic work.** Anthropic says early testers found it "more reliable and sharper in its judgment"; Shopify's tester said it asks the right questions, catches its own mistakes and pushes back when a plan is not sound.
- **More efficient tool calling.** Cursor reported that it exceeds prior Opus models on CursorBench at every effort level while using fewer steps.
- **Fixes for Opus 4.7 habits.** Cognition reported that it fixes the comment verbosity and tool-calling issues seen with Opus 4.7.
- **Effort guidance.** Anthropic says the default `high` effort spends a similar number of tokens on coding as Opus 4.7's default with better results, and recommends `xhigh` for difficult tasks and long asynchronous workflows.

### When to use it

- Existing Opus 4.7 integrations that want a same-price upgrade with no API changes.
- Long-running coding agents and multi-service explorations that need careful planning.
- Professional writing and analysis where tone and style must hold over a long session.
- For new work, Anthropic recommends Claude Opus 5.5, which is cheaper per token.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-opus-4.8",
    messages=[{"role": "user", "content": "Review this plan to split a monolith into three services and point out anything that is not sound before we start."}],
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
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "Our plan: move the users table to a new service first, then billing, then orders, all in one weekend. In at most three sentences, push back on the weakest part of this plan." through Chat Completions, trimmed.

```json
{
  "id": "d24bec3a-99ee…",
  "object": "chat.completion",
  "model": "anthropic/claude-opus-4.8",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The weakest part is doing all three in one weekend — each service cutover needs its own observation window to catch replication lag, partial-write bugs, and…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 164,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 57,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 221
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $5.00 |
| Output | $25.00 |
| Cached input (read) | $0.50 |
| Cache write, 5-minute | $6.25 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Opus 4.7](/models/anthropic/claude-opus-4.7): the predecessor with the same API surface and price
- [Claude Opus 5](/models/anthropic/claude-opus-5): the next Opus at the same $5 / $25, with thinking on by default
- [Claude Opus 5.5](/models/anthropic/claude-opus-5.5): the current Opus at $4 / $20

---
Machine-readable: [`catalog/models/anthropic/claude-opus-4.8.json`](../../../catalog/models/anthropic/claude-opus-4.8.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-opus-4.8
