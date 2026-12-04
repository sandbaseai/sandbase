# Google: Gemini 3 Flash Preview API: pricing, parameters and code examples

`google/gemini-3-flash-preview` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.5 input / $3 output per 1M tokens · **Modes:** sync

Gemini 3 Flash Preview is the preview release of the Flash tier in Google's Gemini 3 series, released in December 2025. Google described it at launch as its most powerful agentic and vibe-coding model to that point, built on Gemini 3 reasoning with multimodal understanding across text, image, video, audio and PDF input. It remains a preview endpoint with no announced shutdown date, and Google recommends Gemini 3.6 Flash as its replacement.

## Pricing

- Input **$0.5** / output **$3** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3-flash-preview", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3-flash-preview', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3-flash-preview", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3-flash-preview", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3 Flash Preview is the preview release of the Flash tier in Google's Gemini 3 series, released on December 17, 2025. Google described it as "frontier intelligence built for speed at a fraction of the cost", "combining Gemini 3's Pro-grade reasoning with Flash-level latency, efficiency and cost." The endpoint has no announced shutdown date, and Google lists Gemini 3.6 Flash as its replacement.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | December 17, 2025 |
| Status | Preview; no shutdown date, replacement Gemini 3.6 Flash |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Always on; levels `minimal`, `low`, `medium` and `high`, default `high` |
| Vendor model ID | `gemini-3-flash-preview` |

### Key capabilities

These points come from Google's launch post and the Gemini API model page.

- **Pro-grade reasoning.** Google reported 90.4% on GPQA Diamond and 33.7% on Humanity's Last Exam without tools, beating Gemini 2.5 Pro.
- **Coding.** 78% on SWE-bench Verified, ahead of the whole 2.5 series and Gemini 3 Pro at launch.
- **Multimodal understanding.** 81.2% on MMMU-Pro, roughly level with Gemini 3 Pro per Google.
- **Speed and token use.** Google cited 3x the speed of 2.5 Pro and 30% fewer tokens on average than 2.5 Pro on typical traffic at the highest thinking level.

### When to use it

- Integrations already built on `gemini-3-flash-preview`.
- Agentic coding, video analysis, data extraction and visual Q&A, the uses Google named at launch.
- Responsive interactive apps that need Gemini 3 reasoning at Flash latency.
- For new projects, Gemini 3.6 Flash, which Google names as the replacement.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3-flash-preview",
    messages=[{"role": "user", "content": "Watch this product demo video and write a step-by-step setup guide based on what the presenter does."}],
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
| Reasoning | By default | A short logic puzzle used 360 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Write three numbered steps for pairing new Bluetooth headphones with a phone, one line each." through Chat Completions, trimmed.

```json
{
  "id": "2fab9ee9-e1a5…",
  "object": "chat.completion",
  "model": "google/gemini-3-flash-preview",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Power on your headphones and hold the pairing button until the status light begins to flash.\n2. Open the Bluetooth settings menu on your phone and ensure…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 346,
    "completion_tokens_details": {
      "reasoning_tokens": 287
    },
    "prompt_tokens": 17,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 363
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.50 |
| Output | $3.00 |
| Cached input (read) | $0.05 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.6 Flash](/models/google/gemini-3.6-flash): Google's named replacement for this preview
- [Gemini 3.1 Pro Preview](/models/google/gemini-3.1-pro-preview): the Pro-tier Gemini 3 model for harder reasoning
- [Gemini 2.5 Flash](/models/google/gemini-2.5-flash): the previous Flash model it replaced as the Gemini app default

---
Machine-readable: [`catalog/models/google/gemini-3-flash-preview.json`](../../../catalog/models/google/gemini-3-flash-preview.json) · Store page: https://www.sandbase.ai/model/google/gemini-3-flash-preview
