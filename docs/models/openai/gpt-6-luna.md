# OpenAI: GPT-6 Luna API: pricing, parameters and code examples

`openai/gpt-6-luna` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0.5 output per 1M tokens · **Modes:** sync

GPT-6 Luna is the smallest, fastest tier of OpenAI's GPT-6 reasoning family, described by OpenAI as its most efficient model for focused, high-volume tasks, with text and image input. It was trained with methods similar to GPT-6 Astra to carry much of that model's strengths into a faster tier. Choose it for high-throughput chat, extraction and lightweight agent steps, and move to GPT-6.1 Sol or GPT-6 Astra when work needs deeper reasoning.

## Pricing

- Input **$0.1** / output **$0.5** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6-luna", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6-luna', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6-luna", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6-luna", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6 Luna is the smallest and lowest-cost tier of OpenAI's GPT-6 family, released on September 22, 2026 together with GPT-6 Sol, below the flagship GPT-6 Astra. OpenAI's model docs call it "our most efficient model for focused, high-volume tasks", and the launch post says the GPT-6 Sol and Luna models help "advancing the frontier on cost efficiency". At launch OpenAI also cut Luna's API price by 50% relative to the earlier list price.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 22, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 18, 2026 |
| Thinking | `reasoning.effort`: `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-6-luna` |

### Key capabilities

These points come from OpenAI's GPT-6 Sol and Luna announcement, the GPT-6 Luna model page and the October 2026 deployment safety report.

- **Coding at max effort.** OpenAI reports 66.6% on DeepSWE 1.1 for Luna at `max` effort, which it calls comparable to Claude Opus 5 and Fable 5 at medium effort, at 93% and 96% lower cost per task.
- **Computer use.** On OSWorld 2.0 offline, OpenAI says Luna at `max` effort exceeds GPT-5.6 Sol at `medium` effort at one tenth of the cost.
- **Automation and factuality.** On AutomationBench at `high` effort, OpenAI says Luna improves on its predecessor by 5.4 percentage points at 58% lower cost per task, and that at higher effort levels its factuality matches GPT-5.6 Sol at about a hundredth of the cost.
- **Full API tool set.** The model page lists Chat Completions, Responses and Batch, plus Responses tools such as web search, file search, code interpreter, computer use, MCP and tool search. Chat Completions supports function calling only with `reasoning_effort` set to `none`.
- **Lower than Sol on frontier risk evals.** OpenAI's October safety report says Luna underperformed GPT-6 Sol, for example 44.66% versus 82.62% on ExploitBench.

### When to use it

- High-volume, focused tasks where cost per call matters most, which is how OpenAI describes the model.
- Extraction, classification and short structured answers, with `reasoning.effort` at `none` or `low` for the lowest latency.
- Cheap agent steps and coding subtasks, raising effort to `high` or `max` when a step needs more care.
- For harder coding and professional work, OpenAI positions GPT-6.1 Sol and GPT-6 Astra above Luna.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6-luna",
    messages=[{"role": "user", "content": "Extract the invoice number, total amount and due date from this text as JSON: Invoice INV-2291, total due $1,480.00 by 15 January 2027."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 16 reasoning tokens. |

### Example response

Real response to "Classify each of these three customer messages as billing, technical or shipping, one label per line: 1) My card was charged twice. 2) The app crashes when I open settings. 3) My parcel has not arrived after ten days." through Chat Completions, trimmed.

```json
{
  "id": "ac28107f-cba4…",
  "object": "chat.completion",
  "model": "openai/gpt-6-luna",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1) Billing  \n2) Technical  \n3) Shipping"
      }
    }
  ],
  "usage": {
    "completion_tokens": 41,
    "completion_tokens_details": {
      "reasoning_tokens": 24
    },
    "prompt_tokens": 58,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 99
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.10 |
| Output | $0.50 |
| Cached input (read) | $0.01 |
| Cache write, 5-minute | $0.125 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6 Luna Pro](/models/openai/gpt-6-luna-pro): the same Luna model run in pro reasoning mode for harder single requests
- [GPT-6.1 Sol](/models/openai/gpt-6.1-sol): OpenAI's updated middle tier, for demanding coding and agentic work
- [GPT-5.6 Luna](/models/openai/gpt-5.6-luna): the previous Luna tier, priced higher than GPT-6 Luna

---
Machine-readable: [`catalog/models/openai/gpt-6-luna.json`](../../../catalog/models/openai/gpt-6-luna.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6-luna
