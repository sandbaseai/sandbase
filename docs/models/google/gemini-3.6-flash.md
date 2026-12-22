# Google: Gemini 3.6 Flash API: pricing, parameters and code examples

`google/gemini-3.6-flash` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.75 input / $3.75 output per 1M tokens · **Modes:** sync

Gemini 3.6 Flash is a multimodal reasoning model in Google's Gemini 3 Flash line, released in July 2026 alongside 3.5 Flash-Lite. Google describes it as delivering frontier-level intelligence at higher speed for real-world agentic work, excelling at code generation, agentic execution and spatial reasoning, and particularly effective in rapid agentic loops with repeated coding iterations. It is Google's recommended replacement for the Gemini 3 Flash preview; 3.7 Flash and 3.8 Flash followed it.

## Pricing

- Input **$0.75** / output **$3.75** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.6-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.6-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.6-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.6-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.6 Flash is a Gemini 3 Flash model released on July 21, 2026 alongside 3.5 Flash-Lite. Google called it "our workhorse model that delivers better coding, knowledge work, and multimodal performance" and says it is "particularly effective for rapid agentic loops involving complex coding cycles and iterations." It is based on Gemini 3.5 Flash, now serves calls to the deprecated 3.5 Flash, and is Google's named replacement for the Gemini 3 Flash preview.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | July 21, 2026 |
| Status | Stable; Google calls it a previous-generation Flash model that remains available for production |
| Based on | Gemini 3.5 Flash |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Always on; levels `minimal`, `low`, `medium` and `high`, default `medium` |
| Vendor model ID | `gemini-3.6-flash` |

### Key capabilities

These points come from Google's launch post, the Gemini 3.6 Flash model card and the Gemini API docs.

- **Coding and ML engineering.** The model card reports 58.7% on SWE-Bench Pro, 49% on DeepSWE v1.1 (3.5 Flash: 37%) and 63.9% on MLE-Bench (3.5 Flash: 49.7%).
- **Computer use.** 83.0% on OSWorld-Verified, with computer use built in as a client-side tool in the Gemini API.
- **Token efficiency.** Google says it uses 17% fewer output tokens than 3.5 Flash on the Artificial Analysis Index, and up to 65% fewer on DeepSWE.
- **Long context.** 91.8% on GDM-MRCR v2 at 128K and 54.0% at 1M tokens, against 26.6% for 3.5 Flash at 1M.
- **Charts.** 85.2% on CharXiv Reasoning without tools and 89.4% with tools.

### When to use it

- Rapid agentic loops with repeated coding iterations.
- Computer-use agents and multi-step knowledge work.
- Multimodal parsing: documents, charts and data analysis feeding into reports.
- Replacing `gemini-3-flash-preview` or `gemini-3.5-flash`, as Google recommends.
- For stronger long-horizon coding at the same introductory price, Google's newer Gemini 3.8 Flash.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.6-flash",
    messages=[{"role": "user", "content": "Write a Python script that reads a CSV of orders, groups revenue by month, and plots it with matplotlib."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 283 reasoning tokens. |

### Example response

Real response to "Give the pandas expression that groups a DataFrame df by month of its 'date' column and sums 'revenue'." through Chat Completions, trimmed.

```json
{
  "id": "1f34d013-1e4e…",
  "object": "chat.completion",
  "model": "google/gemini-3.6-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "To group\n by month, you first ensure the `'date'` column is in datetime format, then use `.\ndt.to_period('M')` (or `dt.month` if you want to group by the…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 339,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 22,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 361
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.75 |
| Output | $3.75 |
| Cached input (read) | $0.075 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.5 Flash](/models/google/gemini-3.5-flash): the model 3.6 Flash is based on; Google routes its calls here
- [Gemini 3.8 Flash](/models/google/gemini-3.8-flash): the newer Flash model with stronger long-horizon coding
- [Gemini 3.5 Flash Lite](/models/google/gemini-3.5-flash-lite): the cheaper sibling released the same day

---
Machine-readable: [`catalog/models/google/gemini-3.6-flash.json`](../../../catalog/models/google/gemini-3.6-flash.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.6-flash
