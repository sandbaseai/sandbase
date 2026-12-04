# OpenAI: GPT-6.1 Sol Pro API: pricing, parameters and code examples

`openai/gpt-6.1-sol-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

GPT-6.1 Sol Pro is the same GPT-6.1 Sol model, OpenAI's near-Astra GPT-6 tier, served in OpenAI's pro reasoning mode rather than as different weights. Pro mode spends more model work on each request before returning a single final answer, which OpenAI says can improve reliability on difficult tasks such as complex optimization, high-value code review and deep analysis. It increases latency and token usage, so standard GPT-6.1 Sol remains the default for routine work.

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
  -d '{"model": "openai/gpt-6.1-sol-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.1-sol-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.1-sol-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.1-sol-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.1 Sol Pro is GPT-6.1 Sol run in OpenAI's pro reasoning mode via `reasoning.mode: "pro"` in the Responses API. GPT-6.1 Sol, released on September 29, 2026, is an upgrade to GPT-6 Sol that OpenAI says "nearly matches GPT-6 Astra's intelligence on agentic coding, computer use, and professional work at one-fifth of Astra's standard input and output token prices." OpenAI's docs describe it as offering "Near-Astra performance for complex work at a lower cost."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 29, 2026 (GPT-6.1 Sol) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | April 30, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API); `reasoning.effort` `low`, `medium` (default), `high`, `xhigh`, `max`, no `none` |
| Vendor model ID | `gpt-6.1-sol` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-6.1 Sol announcement.

- **Same prompt, more model work.** OpenAI's guide says to keep the prompt you use in standard mode and not to ask the model to "use pro mode," "think harder," or produce several candidates; the mode handles that.
- **Astra-level coding at lower cost.** On DeepSWE v1.1, OpenAI says GPT-6.1 Sol matches GPT-6 Astra at roughly one-fifth of the cost and beats GPT-6 Sol's best score by 6.4 points.
- **Documents and business workflows.** OpenAI reports it scores above Opus 5.5 on GDP.pdf at less than half the cost per task, and 4.8 points above GPT-6 Sol on AutomationBench at medium effort.
- **Science has a ceiling.** It more than doubles GPT-6 Sol on Terminal-Bench Science 0.1 at max effort, but OpenAI says GPT-6 Astra, at 68.1%, "should be used for the most difficult scientific research tasks."

### When to use it

- High-value code review or debugging where GPT-6 Astra's price is hard to justify.
- Answering detailed questions about long PDFs with tables, charts and fine print.
- Multi-step business workflows across many tools that need one reliable final result.
- OpenAI's newer GPT-6.2 Sol keeps GPT-6.1 Sol's token prices, so GPT-6.2 Sol Pro is the better default for fresh work; for routine calls use standard GPT-6.1 Sol.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.1-sol-pro",
    messages=[{"role": "user", "content": "Find the concurrency bug in this code and propose a fix: counter = 0; def inc(): global counter; counter += 1  # called from 8 threads"}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 11 reasoning tokens at `low` and 25 at `high`. |

### Example response

Real response to "A sorted ascending list was rotated at an unknown pivot. In two sentences, describe an O(log n) way to find its minimum element." through Chat Completions, trimmed.

```json
{
  "id": "b38c7dcf-6f5d…",
  "object": "chat.completion",
  "model": "openai/gpt-6.1-sol-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Assuming distinct elements, maintain indices `lo` and `hi`, repeatedly set `mid = (lo + hi) // 2`, and update `lo = mid + 1` if `a[mid] > a[hi]`, otherwise set…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 446,
    "completion_tokens_details": {
      "reasoning_tokens": 224
    },
    "prompt_tokens": 1890,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2336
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

- [GPT-6.1 Sol](/models/openai/gpt-6.1-sol): the same model in standard mode.
- [GPT-6.2 Sol Pro](/models/openai/gpt-6.2-sol-pro): the newer Sol in pro mode at the same token prices.
- [GPT-6 Astra Pro](/models/openai/gpt-6-astra-pro): the Astra tier in pro mode, for the hardest science and research.

---
Machine-readable: [`catalog/models/openai/gpt-6.1-sol-pro.json`](../../../catalog/models/openai/gpt-6.1-sol-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.1-sol-pro
