# OpenAI: GPT-5.6 Sol Pro API: pricing, parameters and code examples

`openai/gpt-5.6-sol-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $4 input / $20 output per 1M tokens · **Modes:** sync

GPT-5.6 Sol Pro is the same GPT-5.6 Sol model, the flagship of OpenAI's GPT-5.6 family, served in OpenAI's pro reasoning mode rather than as a separate model. Pro mode spends more model work on each request before returning one final answer, which OpenAI recommends for complex optimization, high-value coding or review, and deep analysis. It brings higher latency and token usage, so standard Sol remains the better choice for routine or latency-sensitive work.

## Pricing

- Input **$4** / output **$20** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.6-sol-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.6-sol-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.6-sol-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.6-sol-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.6 Sol Pro is GPT-5.6 Sol run in OpenAI's pro reasoning mode via `reasoning.mode: "pro"` in the Responses API. GPT-5.6 Sol, released on July 9, 2026, is the "GPT-5.6 flagship model for complex professional work," and the `gpt-5.6` alias routes to it. GPT-5.6 is the family that introduced pro mode to the API, alongside Programmatic Tool Calling and `max` reasoning effort.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | July 9, 2026 (GPT-5.6 Sol) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | February 16, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API); `reasoning.effort` `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-5.6-sol` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-5.6 announcement.

- **Where pro mode started.** OpenAI's GPT-5.6 release added pro mode, and its guide says "If you omit reasoning.effort, GPT-5.6 defaults to medium in both modes."
- **Sol's flagship results.** OpenAI reports a new high of 53.6 on Agents' Last Exam, 80 on the Artificial Analysis Coding Agent Index at max effort, and 62.6% on OSWorld 2.0. These are model results; OpenAI's "ultra" setting in ChatGPT and Codex is a separate multi-agent feature, not pro mode.
- **Replacement for o1-pro.** OpenAI's deprecations page names `gpt-5.6-sol` with `reasoning.mode: pro` as the replacement for `o1-pro`, shut down on October 23, 2026.
- **Live safeguards.** OpenAI says real-time cyber and biology classifiers can block some outputs or pause generation for several seconds mid-stream.

### When to use it

- Complex optimization problems where a small quality gain changes the outcome.
- High-value coding or review on a GPT-5.6 Sol integration.
- Deep analysis with clear evaluation criteria, such as financial models or long reports.
- OpenAI prefers standard mode for routine or latency-sensitive work, so use GPT-5.6 Sol there; newer pro-mode options are GPT-6.2 Sol Pro and GPT-6.2 Astra Pro.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.6-sol-pro",
    messages=[{"role": "user", "content": "Build a next-year revenue forecast from these quarterly figures and state each assumption: Q1 $1.2M, Q2 $1.4M, Q3 $1.5M, Q4 $1.9M."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 0 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Schedule four 1-hour meetings A, B, C and D between 9:00 and 13:00 so that A comes before C, B is not at 10:00, and D is last. Give one valid schedule as four lines." through Chat Completions, trimmed.

```json
{
  "id": "08560a9d-2fb3…",
  "object": "chat.completion",
  "model": "openai/gpt-5.6-sol-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "9:00–10:00 — B  \n10:00–11:00 — A  \n11:00–12:00 — C  \n12:00–13:00 — D"
      }
    }
  ],
  "usage": {
    "completion_tokens": 364,
    "completion_tokens_details": {
      "reasoning_tokens": 208
    },
    "prompt_tokens": 1979,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2343
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $4.00 |
| Output | $20.00 |
| Cached input (read) | $0.40 |
| Cache write, 5-minute | $5.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.6 Sol](/models/openai/gpt-5.6-sol): the same model in standard mode.
- [GPT-5.6 Terra Pro](/models/openai/gpt-5.6-terra-pro): the lower-cost GPT-5.6 tier in pro mode.
- [GPT-6.2 Sol Pro](/models/openai/gpt-6.2-sol-pro): a newer Sol generation in pro mode.

---
Machine-readable: [`catalog/models/openai/gpt-5.6-sol-pro.json`](../../../catalog/models/openai/gpt-5.6-sol-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.6-sol-pro
