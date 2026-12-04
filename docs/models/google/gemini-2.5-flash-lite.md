# Google: Gemini 2.5 Flash Lite API: pricing, parameters and code examples

`google/gemini-2.5-flash-lite` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0.4 output per 1M tokens · **Modes:** sync

Gemini 2.5 Flash-Lite is the lightweight tier of Google's Gemini 2.5 family, released in July 2025 and described by Google as the fastest multimodal model in that family. It is aimed at high-volume classification, simple data extraction and very low-latency applications, with optional thinking and support for text, image, video, audio and PDF input. It remains a stable model with no announced shutdown date; pick Gemini 2.5 Flash for more capability within the same generation.

## Pricing

- Input **$0.1** / output **$0.4** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-2.5-flash-lite", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-2.5-flash-lite', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-2.5-flash-lite", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-2.5-flash-lite", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 2.5 Flash-Lite is the lightweight model of Google's Gemini 2.5 family, previewed on June 17, 2025 and stable since July 22, 2025. Google called it "our fastest and lowest cost" model in the 2.5 family and says it is built to "push the frontier of intelligence per dollar." Google says it "is not deprecated and will continue to be served until further notice", but limits access to existing 2.5 users and points new projects to Gemini 4 Hydrogen or Gemini 3.5 Flash-Lite.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | July 22, 2025 (stable) |
| Status | Stable, no shutdown date; access limited to existing 2.5 users |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | January 2025 |
| Thinking | Off by default; can be turned on with a thinking budget |
| Vendor model ID | `gemini-2.5-flash-lite` |

### Key capabilities

These points come from Google's 2.5 announcements and the Gemini API model page.

- **Lowest cost in the 2.5 family.** Google launched it at $0.10 per 1M input tokens and $0.40 per 1M output tokens.
- **Lower latency than 2.0.** Google says latency is lower than both 2.0 Flash-Lite and 2.0 Flash across a broad set of prompts, with higher quality than 2.0 Flash-Lite on coding, math, science, reasoning and multimodal benchmarks.
- **Optional thinking.** Reasoning is off by default and can be enabled with an adjustable budget for harder tasks.
- **Built-in tools.** Grounding with Google Search, code execution and URL context, with a 1M-token context window.

### When to use it

- High-volume classification and simple data extraction.
- Very low-latency apps where cost and speed matter most.
- Translation at scale; Google's launch customers used it for video translation into more than 180 languages.
- For new projects Google recommends Gemini 3.5 Flash-Lite or Gemini 4 Hydrogen; within the 2.5 generation, 2.5 Flash adds more capability.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-2.5-flash-lite",
    messages=[{"role": "user", "content": "Classify each of these support tickets into billing, shipping, account or other, and return a JSON array."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 335 reasoning tokens at `low` and 695 at `high`. |

### Example response

Real response to "Classify this ticket as billing, shipping, account or other, one word only: 'I was charged twice for my last order.'" through Chat Completions, trimmed.

```json
{
  "id": "f43a579e-7c90…",
  "object": "chat.completion",
  "model": "google/gemini-2.5-flash-lite",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Billing"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 28,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 29
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.10 |
| Output | $0.40 |
| Cached input (read) | $0.01 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 2.5 Flash](/models/google/gemini-2.5-flash): the larger 2.5 model, now deprecated and rerouted by Google
- [Gemini 3.5 Flash Lite](/models/google/gemini-3.5-flash-lite): the current Flash-Lite model Google recommends for new projects
- [Gemini 3.1 Flash Lite](/models/google/gemini-3.1-flash-lite): the Gemini 3 Flash-Lite generation with thinking levels instead of budgets

---
Machine-readable: [`catalog/models/google/gemini-2.5-flash-lite.json`](../../../catalog/models/google/gemini-2.5-flash-lite.json) · Store page: https://www.sandbase.ai/model/google/gemini-2.5-flash-lite
