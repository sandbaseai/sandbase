# Anthropic: Claude Sonnet 4.6 API: pricing, parameters and code examples

`anthropic/claude-sonnet-4.6` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $3 input / $15 output per 1M tokens · **Modes:** sync

Sonnet 4.6 is Anthropic's most capable Sonnet-class model yet, with frontier performance across coding, agents, and professional work. It excels at iterative development, complex codebase navigation, end-to-end project management with memory, polished document creation, and confident computer use for web QA and workflow automation.

## Pricing

- Input **$3** / output **$15** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-sonnet-4.6", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-sonnet-4.6', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-sonnet-4.6", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-sonnet-4.6", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Sonnet 4.6 is a Sonnet model in Anthropic's Claude 4 family, released on February 17, 2026 as the successor to Claude Sonnet 4.5 and now a legacy model replaced by Claude Sonnet 5.5. Anthropic called it "our most capable Sonnet model yet" and "a full upgrade of the model's skills across coding, computer use, long-context reasoning, agent planning, knowledge work, and design."

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | February 17, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Sonnet 5.5 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | August 2025 (reliable); training data through January 2026 |
| Thinking | Adaptive thinking (manual extended thinking deprecated); default effort `high` |
| Vendor model ID | `claude-sonnet-4-6` |
| Retirement | Not sooner than February 17, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Sonnet 4.6 model docs.

- **Preferred over Sonnet 4.5 and Opus 4.5 in Claude Code.** In Anthropic's early testing, users preferred it to Sonnet 4.5 about 70% of the time and to Opus 4.5 59% of the time, citing better instruction following and fewer false claims of success.
- **Computer use.** Anthropic reports a major improvement over earlier Sonnet models, with early users seeing human-level results on tasks like navigating complex spreadsheets and multi-step web forms.
- **Prompt injection resistance.** Anthropic says it is a major improvement over Sonnet 4.5 and performs similarly to Opus 4.6.
- **Long context.** A 1M-token window that Anthropic says can hold entire codebases or dozens of research papers, with better long-horizon planning on Vending-Bench Arena.
- **Frontend and design.** Customers described its visual outputs as more polished, with better layouts and animations.

### When to use it

- Iterative coding in large codebases at $3 / $15 per million tokens.
- Computer-use agents for web QA and form-based workflows.
- Frontend work and financial analysis, which Anthropic says customers singled out.
- For new work, Anthropic recommends Claude Sonnet 5.5, which is also cheaper per token.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-sonnet-4.6",
    messages=[{"role": "user", "content": "Fill out this multi-step signup form for a test user and report each field you entered."}],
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
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 65 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "Write a CSS rule that centers a 320px-wide card both horizontally and vertically inside the viewport. Reply with the CSS only, at most six lines." through Chat Completions, trimmed.

```json
{
  "id": "46600205-00f4…",
  "object": "chat.completion",
  "model": "anthropic/claude-sonnet-4.6",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```css\n.card {\n  width: 320px;\n  position: fixed;\n  top: 50%;\n  left: 50%;\n  transform: translate(-50%, -50%);\n}\n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 53,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 41,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 94
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $3.00 |
| Output | $15.00 |
| Cached input (read) | $0.30 |
| Cache write, 5-minute | $3.75 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Sonnet 5](/models/anthropic/claude-sonnet-5): the next Sonnet at $2 / $10
- [Claude Sonnet 5.5](/models/anthropic/claude-sonnet-5.5): the current Sonnet
- [Claude Opus 4.6](/models/anthropic/claude-opus-4.6): the Opus released alongside it, at $5 / $25

---
Machine-readable: [`catalog/models/anthropic/claude-sonnet-4.6.json`](../../../catalog/models/anthropic/claude-sonnet-4.6.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-sonnet-4.6
