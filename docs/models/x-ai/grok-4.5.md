# xAI: Grok 4.5 API: pricing, parameters and code examples

`x-ai/grok-4.5` · LLM · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $6 output per 1M tokens · **Modes:** sync

Grok 4.5 is an xAI reasoning model for coding, agentic tasks and knowledge work, released on the xAI API in July 2026 and trained alongside Cursor. xAI emphasizes token-efficient reasoning on real engineering tasks, fast serving, and office work such as building Excel models, PowerPoint diagrams and Word documents. It accepts text and image input with configurable reasoning effort; Grok 4.6 and Grok 4.7 later succeeded it as xAI's flagship.

## Pricing

- Input **$2** / output **$6** per 1M tokens (USD)
- cache read multiplier: 0.15

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-4.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='x-ai/grok-4.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "x-ai/grok-4.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "x-ai/grok-4.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Grok 4.5 is an xAI reasoning model for coding, agent tasks and knowledge work, released on July 16, 2026 and trained alongside Cursor. xAI (now SpaceXSI) called it "our strongest model ever" at launch and said it "delivers the highest intelligence per unit of time and cost." Grok 4.6 and then Grok 4.7 have since replaced it as xAI's flagship.

### Model specs

| Spec | Value |
|---|---|
| Developer | xAI (SpaceXSI) |
| Released | July 16, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 500,000 tokens |
| Max output | 450,000 tokens per request (`max_tokens`) |
| Thinking | Always reasons; `reasoning_effort` `low`, `medium`, `high` (default). `xhigh` is treated as `high`; `none` returns a 400 error. |
| Vendor model ID | `grok-4.5` (aliases `grok-4.5-latest`, `grok-build-latest`) |

### Key capabilities

These points come from xAI's Grok 4.5 announcement, release notes and API model docs.

- **Token-efficient coding.** xAI reports that on SWE Bench Pro Grok 4.5 used 15,954 output tokens per task on average against 67,020 for Opus 4.8 at max effort, "4.2x fewer tokens", with a 64.7% resolve rate (Opus 4.8 max: 69.2%).
- **Long engineering tasks.** xAI reports 29.0% on SWE Marathon (Opus 4.8 max: 26.0%) and 83.3% on Terminal Bench 2.1 (GPT 5.5 xhigh: 83.4%). It highlights "challenging Rust and C/C++ tasks" and full apps from a single prompt.
- **Fast serving.** xAI says it is "served at fast-model speeds of 80 TPS" and solves tasks "in under half the number of steps" of comparable models.
- **Office work.** xAI shows it building Excel models with web research and multi-sheet formulas, PowerPoint diagrams from native shapes, and Word prose, with plugins for Word, PowerPoint, Excel and Outlook.
- **Training.** Trained on "tens of thousands of NVIDIA GB300 GPUs" with reinforcement learning on "hundreds of thousands of tasks", mostly multi-step software engineering.

### When to use it

- Coding agents where output token count and latency matter, such as Rust and C/C++ work.
- Building spreadsheets, slide diagrams and Word documents from instructions.
- Workloads that reuse long prompts, since its cached input price ($0.30 per 1M) is lower than Grok 4.6 and 4.7.
- xAI now positions Grok 4.7 as its most capable coding and knowledge-work model at the same input and output price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="x-ai/grok-4.5",
    messages=[{"role": "user", "content": "Find the bug in this Rust function and return a corrected version: fn last(v: &Vec<i32>) -> i32 { v[v.len()] }"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 214 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In C, this line crashes when s is NULL: size_t n = strlen(s); Rewrite it safely in one line and explain the fix in one sentence." through Chat Completions, trimmed.

```json
{
  "id": "955cbc55-e8c0…",
  "object": "chat.completion",
  "model": "x-ai/grok-4.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```c\nsize_t n = s ? strlen(s) : 0;\n```\n\nOnly call `strlen` when `s` is non-null; otherwise use `0` so a null pointer never reaches `strlen`."
      }
    }
  ],
  "usage": {
    "completion_tokens": 214,
    "completion_tokens_details": {
      "reasoning_tokens": 166
    },
    "prompt_tokens": 1249,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 1152
    },
    "total_tokens": 1463
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $6.00 |
| Cached input (read) | $0.30 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Grok 4.7](/models/x-ai/grok-4.7): current flagship at the same $2/$6 price, with `xhigh` effort and higher coding scores
- [Grok 4.6](/models/x-ai/grok-4.6): its direct successor, adding `xhigh` effort at a higher cached-input price
- [Grok 4.3](/models/x-ai/grok-4.3): older, cheaper model with a 1M context and optional reasoning

---
Machine-readable: [`catalog/models/x-ai/grok-4.5.json`](../../../catalog/models/x-ai/grok-4.5.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-4.5
