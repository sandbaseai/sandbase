# Anthropic: Claude Opus 4.7 API: pricing, parameters and code examples

`anthropic/claude-opus-4.7` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $5 input / $25 output per 1M tokens · **Modes:** sync

Opus 4.7 is the next generation of Anthropic's Opus family, built for long-running, asynchronous agents. Building on the coding and agentic strengths of Opus 4.6, it delivers stronger performance on complex, multi-step tasks and more reliable agentic execution across extended workflows. It is especially effective for asynchronous agent pipelines where tasks unfold over time - large codebases, multi-stage debugging, and end-to-end project orchestration.

Beyond coding, Opus 4.7 brings improved knowledge work capabilities - from drafting documents and building presentations to analyzing data. It maintains coherence across very long outputs and extended sessions, making it a strong default for tasks that require persistence, judgment, and follow-through.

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
  -d '{"model": "anthropic/claude-opus-4.7", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-opus-4.7', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-opus-4.7", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-opus-4.7", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Opus 4.7 is an Opus model in Anthropic's Claude 4 family, released on April 16, 2026 as the successor to Claude Opus 4.6 and now a legacy model replaced by Claude Opus 5.5. Anthropic called it "a notable improvement on Opus 4.6 in advanced software engineering, with particular gains on the most difficult tasks." It was the first model to ship with Anthropic's automatic cyber safeguards.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | April 16, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Opus 5.5 |
| Input | Text, images (up to 2,576 pixels on the long edge) |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | January 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking (off unless requested); default effort `high`; levels `low`, `medium`, `high`, `xhigh`, `max` |
| Vendor model ID | `claude-opus-4-7` |
| Retirement | Not sooner than April 16, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Opus 4.7 model docs.

- **Hard coding work with less supervision.** Anthropic says users can hand off their hardest coding work to it, and that it "devises ways to verify its own outputs before reporting back."
- **Higher-resolution vision.** It accepts images up to 2,576 pixels on the long edge (about 3.75 megapixels), more than three times as many pixels as earlier Claude models, which helps with dense screenshots and diagrams.
- **New `xhigh` effort level.** Added between `high` and `max`; Anthropic recommends starting at `high` or `xhigh` for coding and agentic use.
- **New tokenizer.** Anthropic notes the same input can map to roughly 1.0 to 1.35 times as many tokens as on Opus 4.6, and the model thinks more at higher effort.
- **Task budgets (beta).** Launched with Opus 4.7 so developers can guide token spend across longer runs.

### When to use it

- Computer-use agents and data extraction that depend on fine visual detail.
- Long-running coding, CI and automation workflows.
- Professional output such as interfaces, slides and documents.
- For new work, Anthropic recommends Claude Opus 5.5; Opus 4.8 is the drop-in upgrade with the same API.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-opus-4.7",
    messages=[{"role": "user", "content": "Read this dense dashboard screenshot and list every metric that is in the red."}],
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
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 12 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "A screenshot description lists: CPU 92% (red), Memory 61% (green), Disk 88% (amber), Error rate 4.1% (red). In one line each, list the red metrics and which one to investigate first." through Chat Completions, trimmed.

```json
{
  "id": "b0da2807-2852…",
  "object": "chat.completion",
  "model": "anthropic/claude-opus-4.7",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**Red metrics:** CPU 92% and Error rate 4.1%.\n\n**Investigate first:** Error rate 4.1% — errors mean users are already failing, whereas high CPU may be a cause…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 111,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 80,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 191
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

- [Claude Opus 4.8](/models/anthropic/claude-opus-4.8): the successor with the same API surface and price, and fewer tool-calling issues
- [Claude Opus 4.6](/models/anthropic/claude-opus-4.6): the predecessor with the older tokenizer and lower-resolution vision
- [Claude Opus 5.5](/models/anthropic/claude-opus-5.5): the current Opus at $4 / $20

---
Machine-readable: [`catalog/models/anthropic/claude-opus-4.7.json`](../../../catalog/models/anthropic/claude-opus-4.7.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-opus-4.7
