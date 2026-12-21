# OpenAI: GPT-5.2 API: pricing, parameters and code examples

`openai/gpt-5.2` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.75 input / $14 output per 1M tokens · **Modes:** sync

GPT-5.2 is OpenAI's GPT-5 series flagship released in December 2025, positioned by OpenAI for complex professional work and long-running agents, with text and image input and text output. It offers configurable reasoning effort from none up to an extra-high setting, and OpenAI highlights its performance on well-specified knowledge work across dozens of occupations alongside coding and tool use. OpenAI now calls it a previous flagship, with GPT-5.4 following it.

## Pricing

- Input **$1.75** / output **$14** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.2", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.2', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.2", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.2", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.2 is a GPT-5 series flagship that OpenAI announced on December 11, 2025, the successor to GPT-5.1. OpenAI introduced it as "the most advanced frontier model for professional work and long-running agents" and said that on GDPval it was "our first model that performs at or above a human expert level." OpenAI's model docs now call it the "previous flagship model for professional work with configurable reasoning effort" and recommend its latest flagship instead.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | December 11, 2025 |
| Status | Previous flagship; OpenAI recommends GPT-6.2 Astra |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | August 31, 2025 |
| Thinking | Reasoning effort `none` (default), `low`, `medium`, `high`, `xhigh` |
| Vendor model ID | `gpt-5.2` (snapshot `gpt-5.2-2025-12-11`) |

### Key capabilities

These points come from OpenAI's GPT-5.2 announcement and API model docs.

- **Expert-level knowledge work.** OpenAI reports 70.9% wins or ties against industry professionals on GDPval, up from 38.8% for GPT-5, and 68.4% on internal investment banking spreadsheet tasks (GPT-5.1: 59.1%).
- **New `xhigh` effort.** GPT-5.2 added a fifth reasoning effort level, `xhigh`, "for tasks where quality is most important."
- **Long documents.** OpenAI says it was "the first model we've seen that achieves near 100% accuracy on the 4-needle MRCR variant (out to 256k tokens)." It also works with the Responses `/compact` endpoint for long, tool-heavy workflows.
- **Coding and reasoning.** It reports 80.0% on SWE-bench Verified (GPT-5.1: 76.3%), 55.6% on SWE-Bench Pro (GPT-5.1: 50.8%) and 52.9% on ARC-AGI-2 (GPT-5.1: 17.6%).
- **Vision.** It reports 86.3% on ScreenSpot-Pro with Python (GPT-5.1: 64.2%); OpenAI recommends turning on the Python tool for vision tasks.

### When to use it

- Workloads already validated on GPT-5.2 that need stable behavior.
- Summarizing long documents and answering questions about uploaded files, which OpenAI lists as Thinking uses.
- Coding, step-by-step math and logic, and planning.
- For new work, OpenAI's docs recommend GPT-6.2 Astra; GPT-5.4 was its direct successor.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.2",
    messages=[{"role": "user", "content": "Summarize the key findings, methods and limitations of this research abstract in five bullet points."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 46 reasoning tokens. |

### Example response

Real response to "Summarize in two sentences what a randomized controlled trial is and why researchers use one instead of an observational study." through Chat Completions, trimmed.

```json
{
  "id": "6f396e82-6986…",
  "object": "chat.completion",
  "model": "openai/gpt-5.2",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "A randomized controlled trial (RCT) is a study in which participants are randomly assigned to receive an intervention (or a control/placebo) and outcomes are…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 83,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 29,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 112
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.75 |
| Output | $14.00 |
| Cached input (read) | $0.175 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.4](/models/openai/gpt-5.4): the direct successor, with native computer use and a 1.05M context window
- [GPT-5.1](/models/openai/gpt-5.1): the previous flagship, without the `xhigh` effort level
- [GPT-6.2 Astra](/models/openai/gpt-6.2-astra): the current flagship that OpenAI's GPT-5.2 docs recommend

---
Machine-readable: [`catalog/models/openai/gpt-5.2.json`](../../../catalog/models/openai/gpt-5.2.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.2
