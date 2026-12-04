# Google: Gemini 3.5 Flash Lite API: pricing, parameters and code examples

`google/gemini-3.5-flash-lite` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $2.5 output per 1M tokens · **Modes:** sync

Gemini 3.5 Flash-Lite is the low-latency, high-throughput tier of Google's Gemini 3.5 family, released in July 2026 and described by Google as its fastest 3.5-class model. It is optimized for subagent tasks, document parsing, high-volume agentic workflows and simple data extraction where latency and throughput matter most. It accepts text, image, video, audio and PDF input, supports thinking and tool use, and is Google's recommended successor to Gemini 3.1 Flash-Lite.

## Pricing

- Input **$0.3** / output **$2.5** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.5-flash-lite", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.5-flash-lite', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.5-flash-lite", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.5-flash-lite", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.5 Flash-Lite is the low-latency, high-throughput model of Google's Gemini 3.5 generation, released on July 21, 2026 together with 3.6 Flash. Google calls it "our fastest, most cost-effective 3.5-class model" and a "low-latency, cost-effective multimodal model" for subagent tasks and document parsing. It is based on Gemini 3.1 Flash-Lite, and Google names it the successor to 3.1 Flash-Lite and the reroute target for the deprecated 2.5 Flash.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | July 21, 2026 |
| Status | Stable |
| Based on | Gemini 3.1 Flash-Lite |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Always on; levels `minimal`, `low`, `medium` and `high`, default `minimal` |
| Vendor model ID | `gemini-3.5-flash-lite` |

### Key capabilities

These points come from Google's launch post, the Gemini 3.5 Flash-Lite model card and the Gemini API docs.

- **Speed.** Google cites 350 output tokens per second, measured by Artificial Analysis.
- **Agentic coding for its tier.** The model card reports 54.2% on SWE-Bench Pro (3.1 Flash-Lite: 38.3%) and 54.0% on Terminal-bench 2.1 (3.1 Flash-Lite: 31.0%).
- **Computer use.** 74.0% on OSWorld-Verified, above Gemini 3 Flash's 65.1% per Google, with computer use available as a built-in tool.
- **Long context.** 72.2% on GDM-MRCR v2 at 128K, up from 60.1% for 3.1 Flash-Lite.
- **Scalable thinking.** Google recommends `minimal` and `low` for cheap high-volume calls and higher levels for multi-step subagent work.

### When to use it

- Subagent tasks inside a larger agent pipeline.
- Document parsing and simple data extraction at high volume.
- Agentic search and other latency-sensitive features.
- Migrating from Gemini 3.1 Flash-Lite or Gemini 2.5 Flash, as Google recommends.
- For heavier coding and reasoning, Gemini 3.6 Flash or Gemini 3.8 Flash.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.5-flash-lite",
    messages=[{"role": "user", "content": "Extract the invoice number, date, vendor and total from this invoice text and return them as JSON."}],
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
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Not visible | `reasoning_effort` is accepted, but `reasoning_tokens` was 0 on every call, including a harder math question at `high`, and no reasoning text is returned. |

### Example response

Real response to "Extract the date and total from: 'Invoice 4471, issued 3 March 2026, amount due EUR 1,280.50.' Reply as JSON." through Chat Completions, trimmed.

```json
{
  "id": "f8186af6-915f…",
  "object": "chat.completion",
  "model": "google/gemini-3.5-flash-lite",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```json\n{\n  \"date\": \"3 March 2026\",\n  \"total\": \"EUR 1,280.50\"\n}\n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 39,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 42,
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
| Input | $0.30 |
| Output | $2.50 |
| Cached input (read) | $0.03 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.1 Flash Lite](/models/google/gemini-3.1-flash-lite): the model it is based on and replaces, with a May 7, 2027 shutdown
- [Gemini 3.6 Flash](/models/google/gemini-3.6-flash): the larger Flash model released the same day
- [Gemini 2.5 Flash](/models/google/gemini-2.5-flash): a deprecated model whose API calls Google now routes to 3.5 Flash-Lite

---
Machine-readable: [`catalog/models/google/gemini-3.5-flash-lite.json`](../../../catalog/models/google/gemini-3.5-flash-lite.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.5-flash-lite
