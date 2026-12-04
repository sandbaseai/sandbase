# Google: Gemini 3.8 Flash API: pricing, parameters and code examples

`google/gemini-3.8-flash` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $7.5 output per 1M tokens · **Modes:** sync

Gemini 3.8 Flash is a Flash-tier reasoning model in Google's Gemini 3 series, released in September 2026 and described by Google as its most intelligent Flash model as of release. Google positions it for long-horizon software engineering, autonomous agents and complex enterprise workflows, with significant gains over 3.7 Flash in coding, agentic tasks and multi-step reasoning in specialized domains. It accepts text, image, video, audio and PDF input with text output, and suits demanding agentic and coding work.

## Pricing

- Input **$1.5** / output **$7.5** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.8-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.8-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.8-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.8-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.8 Flash is a Flash-tier reasoning model in Google's Gemini 3 series, released on September 2, 2026, three weeks after 3.7 Flash. Google called it "our most intelligent workhorse model" and "our best reasoning and coding model yet, at the same speed and low cost of 3.7." The model card says it is based on Gemini 3.7 Flash; Google's model list now describes it as a previous-generation Flash model next to Gemini 4.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | September 2, 2026 |
| Status | Stable |
| Based on | Gemini 3.7 Flash |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Always on; levels `low`, `medium` and `high`, default `medium`; `minimal` returns an error |
| Vendor model ID | `gemini-3.8-flash` |

### Key capabilities

These points come from Google's launch post, the Gemini 3.8 Flash model card and the Gemini API docs.

- **Long-horizon software engineering.** The model card reports 73.7% on DeepSWE v1.1 (3.7 Flash: 65.3%) and 89.4% on Terminal-bench 2.1.
- **Professional-domain reasoning.** 61.4% on Vals Finance Agent v2 and 10.0% on Harvey's Legal Agent Benchmark, both the top scores in the card's table.
- **Expert reasoning and science.** 54.9% on HLE-Verified and 86.2% on LABBench2.
- **Charts and video.** 86.2% on CharXiv Reasoning without tools and 87.8% on LVBench in agentic mode.
- **Computer use.** 59.0% on OSWorld-2.0, up from 50.6% for 3.7 Flash.

### When to use it

- Long-horizon coding and autonomous agents where Flash pricing matters.
- Multi-step reasoning in finance, legal and STEM work.
- Existing `gemini-3.7-flash` and `gemini-2.5-pro` calls, which Google now routes to this model.
- Google notes 3.8 Flash reasons and calls tools more, so use a lower effort level when efficiency matters most.
- For newer Gemini 4 models at similar cost per task, Google suggests Gemini 4 Hydrogen.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.8-flash",
    messages=[{"role": "user", "content": "Read this 10-K excerpt and list the three largest year-over-year changes in operating expenses with the reasons given."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 289 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In one sentence each, define operating margin and free cash flow." through Chat Completions, trimmed.

```json
{
  "id": "9dd90c14-0e2f…",
  "object": "chat.completion",
  "model": "google/gemini-3.8-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "* **Operating Margin:** Operating margin is a profitability metric that measures the percentage of revenue remaining after covering production costs and…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 375,
    "completion_tokens_details": {
      "reasoning_tokens": 297
    },
    "prompt_tokens": 9518,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 9893
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.50 |
| Output | $7.50 |
| Cached input (read) | $0.15 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.7 Flash](/models/google/gemini-3.7-flash): the model it is based on; Google now routes 3.7 Flash calls here
- [Gemini 4 Hydrogen](/models/google/gemini-4-hydrogen): the Gemini 4 successor Google suggests for migrating Flash workloads
- [Gemini 3.6 Flash](/models/google/gemini-3.6-flash): the earlier Flash model, still supported, with a `minimal` thinking level

---
Machine-readable: [`catalog/models/google/gemini-3.8-flash.json`](../../../catalog/models/google/gemini-3.8-flash.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.8-flash
