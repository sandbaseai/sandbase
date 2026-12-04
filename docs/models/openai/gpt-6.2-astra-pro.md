# OpenAI: GPT-6.2 Astra Pro API: pricing, parameters and code examples

`openai/gpt-6.2-astra-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $8 input / $40 output per 1M tokens · **Modes:** sync

GPT-6.2 Astra Pro is the same GPT-6.2 Astra model served in OpenAI's pro reasoning mode rather than as different weights. Pro mode spends more model work on each request before returning a single final answer, which can improve reliability on the hardest reasoning, research and engineering tasks. It increases latency and token usage, so standard GPT-6.2 Astra remains the default for most work.

## Pricing

- Input **$8** / output **$40** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6.2-astra-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.2-astra-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.2-astra-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.2-astra-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.2 Astra Pro is GPT-6.2 Astra run in OpenAI's pro reasoning mode, which developers turn on with `reasoning.mode: "pro"` in the Responses API; OpenAI does not publish it as a separate model ID. GPT-6.2 Astra launched on November 17, 2026 as OpenAI's "new frontier model for your hardest projects." OpenAI says pro mode "applies more model work to a request before returning a single final answer."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | November 17, 2026 (GPT-6.2 Astra) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 18, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API) combined with `reasoning.effort`; the API rejects effort `none` |
| Vendor model ID | `gpt-6.2-astra` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-6.2 Astra and Sol announcement.

- **More work per answer on OpenAI's top model.** OpenAI says pro mode "can improve reliability on difficult tasks, but it increases latency," and the extra tokens appear in reported usage and are billed at GPT-6.2 Astra's standard token rates.
- **Astra's professional-work results.** On Agents' Last Exam, OpenAI reports GPT-6.2 Astra 5.2 points above GPT-6 Astra at less than a third of the cost, and 9 percentage points higher on Terminal-Bench-Science 0.1. OpenAI publishes these for the model, not separately for pro mode.
- **Documents, code and CAD.** OpenAI says its slides, spreadsheets and documents follow templates and field conventions more closely, it writes cleaner code, and its more precise computer use reaches individual parts and connections in CAD and simulation tools.
- **Tighter safeguards.** GPT-6.2 Astra meets OpenAI's Critical threshold for cybersecurity and is its first externally released model at the High threshold for AI self-improvement, so some security-testing requests are restricted.

### When to use it

- Complex optimization, high-value code review or deep analysis, the cases OpenAI's pro-mode guide names, when the task runs on Astra.
- Scientific or quantitative analysis where one well-checked final answer matters more than speed.
- High-stakes deliverables such as valuation workbooks or legal memos built from source files.
- OpenAI advises standard mode "for routine, latency-sensitive, or high-volume work"; standard GPT-6.2 Astra or the cheaper GPT-6.2 Sol Pro fits those better.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.2-astra-pro",
    messages=[{"role": "user", "content": "Review this database migration plan for failure modes that could cause data loss, and return the three most important risks in severity order: 1) add a NOT NULL column, 2) backfill it in one transaction, 3) drop the old column."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 11 reasoning tokens. |

### Example response

Real response to "How many positive integers n up to 1000 make n^2 + 1 divisible by 5? Give the count and a one-sentence justification." through Chat Completions, trimmed.

```json
{
  "id": "e1467d39-f163…",
  "object": "chat.completion",
  "model": "openai/gpt-6.2-astra-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**400**, since \\(5\\mid n^2+1\\) exactly when \\(n\\equiv 2\\) or \\(3\\pmod 5\\), and each residue occurs 200 times from 1 to 1000."
      }
    }
  ],
  "usage": {
    "completion_tokens": 143,
    "completion_tokens_details": {
      "reasoning_tokens": 8
    },
    "prompt_tokens": 1827,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1970
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $8.00 |
| Output | $40.00 |
| Cached input (read) | $0.40 |
| Cache write, 5-minute | $10.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.2 Astra](/models/openai/gpt-6.2-astra): the same model in standard mode, with lower latency and token use.
- [GPT-6.2 Sol Pro](/models/openai/gpt-6.2-sol-pro): pro mode on the cheaper GPT-6.2 tier for everyday hard work.
- [GPT-6 Astra Pro](/models/openai/gpt-6-astra-pro): the previous Astra generation in pro mode.

---
Machine-readable: [`catalog/models/openai/gpt-6.2-astra-pro.json`](../../../catalog/models/openai/gpt-6.2-astra-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.2-astra-pro
