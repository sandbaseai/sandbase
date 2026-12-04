# OpenAI: GPT-5.5 API: pricing, parameters and code examples

`openai/gpt-5.5` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $5 input / $30 output per 1M tokens · **Modes:** sync

GPT-5.5 is an OpenAI flagship reasoning model with text and image input, made available in the API in April 2026 and described by OpenAI as built for complex professional work. OpenAI positions it for writing and debugging code, online research, data analysis, creating documents and spreadsheets, and operating software across tools until a task is done. It succeeds GPT-5.4 at similar per-token latency, and a pinned snapshot dated 2026-04-23 is available for fixed-version workloads.

## Pricing

- Input **$5** / output **$30** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.5 is an OpenAI flagship reasoning model, announced on April 23, 2026 and made available in the API on April 24, 2026, as the successor to GPT-5.4. OpenAI calls it "our smartest and most intuitive to use model yet" and describes it in its model docs as "a flagship model for the most complex professional work." OpenAI says it matches GPT-5.4's per-token latency in real-world serving while using fewer tokens on the same tasks. OpenAI's announcement page now lists GPT-6.2 Astra and Sol as its newer models.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | April 23, 2026 (API: April 24, 2026) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | December 1, 2025 |
| Thinking | Reasoning effort `none`, `low`, `medium` (default), `high`, `xhigh` |
| Vendor model ID | `gpt-5.5` (snapshot `gpt-5.5-2026-04-23`) |

### Key capabilities

These points come from OpenAI's GPT-5.5 announcement and API model docs.

- **Agentic coding.** OpenAI calls it "our strongest agentic coding model to date." It reports 82.7% on Terminal-Bench 2.0 (GPT-5.4: 75.1%) and 73.1% on OpenAI's internal Expert-SWE eval (GPT-5.4: 68.5%), while using fewer tokens than GPT-5.4.
- **Professional knowledge work.** OpenAI says it "excels at writing and debugging code, researching online, analyzing data, creating documents and spreadsheets." It reports 84.9% wins or ties on GDPval (GPT-5.4: 83.0%) and 88.5% on OpenAI's internal investment banking modeling tasks (GPT-5.4: 87.3%).
- **Long context.** On the MRCR v2 8-needle test at 512K to 1M tokens, OpenAI reports 74.0% against 36.6% for GPT-5.4, and 45.4% on Graphwalks BFS at 1M tokens (GPT-5.4: 9.4%).
- **Computer use and tools.** It reports 78.7% on OSWorld-Verified (GPT-5.4: 75.0%) and 98.0% on Tau2-bench Telecom (GPT-5.4: 92.8%). In the Responses API it supports function calling, web search, file search, tool search, code interpreter, hosted shell, apply patch, skills, computer use and MCP.
- **Abstract reasoning.** OpenAI reports 85.0% on ARC-AGI-2 Verified, up from 73.3% for GPT-5.4.

### When to use it

- Multi-step coding work where the model writes, runs and debugs code until a task is finished.
- Data analysis and building documents and spreadsheets, which OpenAI names as core uses.
- Online research and information synthesis across many sources or very long inputs.
- Agents that operate software and move across tools with little step-by-step guidance.
- For harder questions where higher accuracy is worth more latency and cost, OpenAI offers GPT-5.5 Pro.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.5",
    messages=[{"role": "user", "content": "I have monthly revenue for Q1: January 120000, February 135000, March 128000. Compute month-over-month growth and summarize the trend."}],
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
| Reasoning | By default | A short logic puzzle used 20 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A spreadsheet column holds these quarterly sales figures: 42, 51, 47, 63. Give the total, the average, and the quarter with the largest increase over the previous quarter, one line each." through Chat Completions, trimmed.

```json
{
  "id": "3e409fd2-0851…",
  "object": "chat.completion",
  "model": "openai/gpt-5.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Total: 203  \nAverage: 50.75  \nLargest increase: Q4 over Q3 (+16)"
      }
    }
  ],
  "usage": {
    "completion_tokens": 88,
    "completion_tokens_details": {
      "reasoning_tokens": 59
    },
    "prompt_tokens": 50,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 138
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $5.00 |
| Output | $30.00 |
| Cached input (read) | $0.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.5 Pro](/models/openai/gpt-5.5-pro): the same generation run with more compute per request, for harder, higher-accuracy work
- [GPT-5.4](/models/openai/gpt-5.4): the previous flagship, with a lower per-token price and an older knowledge cutoff
- [GPT-6.2 Astra](/models/openai/gpt-6.2-astra): OpenAI's newer flagship, which the GPT-5.5 announcement page now points to

---
Machine-readable: [`catalog/models/openai/gpt-5.5.json`](../../../catalog/models/openai/gpt-5.5.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.5
