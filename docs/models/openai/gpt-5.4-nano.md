# OpenAI: GPT-5.4 Nano API: pricing, parameters and code examples

`openai/gpt-5.4-nano` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 input / $1.25 output per 1M tokens · **Modes:** sync

GPT-5.4 nano is the smallest and fastest tier of OpenAI's GPT-5.4 family, released in March 2026 with text and image input and text output. OpenAI recommends it for tasks where speed matters most, such as classification, data extraction, ranking and coding subagents that handle simpler supporting work. Choose it for high-volume pipelines; unlike GPT-5.4 mini, it does not support the computer use or tool search tools.

## Pricing

- Input **$0.2** / output **$1.25** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.4-nano", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.4-nano', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.4-nano", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.4-nano", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.4 nano is the smallest model in OpenAI's GPT-5.4 family, released to the API on March 17, 2026 together with GPT-5.4 mini. OpenAI calls it "the smallest, cheapest version of GPT-5.4 for tasks where speed and cost matter most" and lists it in its docs as its "cheapest GPT-5.4-class model for simple high-volume tasks." It is available only in the API, and OpenAI has since deprecated it in favor of GPT-6 Luna.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | March 17, 2026 |
| Status | Deprecated; OpenAI shuts it down on April 1, 2027 and recommends `gpt-6-luna` |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | August 31, 2025 |
| Thinking | `reasoning.effort`: `none` (default), `low`, `medium`, `high`, `xhigh` |
| Vendor model ID | `gpt-5.4-nano` (snapshot `gpt-5.4-nano-2026-03-17`) |

### Key capabilities

These points come from OpenAI's GPT-5.4 mini and nano announcement and the GPT-5.4 nano model page.

- **Made for simple, high-volume work.** OpenAI recommends it "for classification, data extraction, ranking, and coding subagents that handle simpler supporting tasks" and calls it a significant upgrade over GPT-5 nano.
- **Scores at `xhigh` effort.** OpenAI reports 52.4% on SWE-Bench Pro (Public) and 82.8% on GPQA Diamond, compared with 45.7% and 81.6% for GPT-5 mini at high effort.
- **Reasoning off by default.** Its default effort is `none`, so it answers without a reasoning step until you raise `reasoning.effort`.
- **Most built-in tools, with two gaps.** In the Responses API it supports web search, file search, code interpreter, hosted shell, apply patch, skills and MCP, but not computer use or tool search. Function calling and Structured Outputs work; fine-tuning does not.

### When to use it

- Labeling or classifying large volumes of short texts.
- Pulling fields from text or images into a fixed JSON schema.
- Ranking or reranking candidate results inside a pipeline.
- Coding subagents that handle simple supporting steps, such as searching files, for a larger model.
- OpenAI has deprecated GPT-5.4 nano and names GPT-6 Luna as its replacement. For computer use or tool search, OpenAI points to GPT-5.4 mini.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.4-nano",
    messages=[{"role": "user", "content": "Classify this support ticket as billing, bug or feature request: 'I was charged twice this month.'"}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 31 reasoning tokens. |

### Example response

Real response to "Extract the company name, invoice number and total from this text as JSON: 'Invoice INV-2291 from Northwind Traders, total due $1,480.00 by March 30.'" through Chat Completions, trimmed.

```json
{
  "id": "3d59b44d-1c2e…",
  "object": "chat.completion",
  "model": "openai/gpt-5.4-nano",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "{\n  \"company_name\": \"Northwind Traders\",\n  \"invoice_number\": \"INV-2291\",\n  \"total\": 1480.00\n}"
      }
    }
  ],
  "usage": {
    "completion_tokens": 36,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 45,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 81
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.20 |
| Output | $1.25 |
| Cached input (read) | $0.02 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6 Luna](/models/openai/gpt-6-luna): OpenAI's recommended replacement after GPT-5.4 nano's deprecation.
- [GPT-5.4 Mini](/models/openai/gpt-5.4-mini): the next size up, which adds computer use and tool search.
- [GPT-5.4](/models/openai/gpt-5.4): the full GPT-5.4 model for harder reasoning and coding.

---
Machine-readable: [`catalog/models/openai/gpt-5.4-nano.json`](../../../catalog/models/openai/gpt-5.4-nano.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.4-nano
