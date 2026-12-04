# Google: Gemini 3.1 Flash Lite API: pricing, parameters and code examples

`google/gemini-3.1-flash-lite` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.25 input / $1.5 output per 1M tokens · **Modes:** sync

Gemini 3.1 Flash-Lite is the generally available, low-latency Flash-Lite tier of Google's Gemini 3 series, released in May 2026 as the stable successor to the 3.1 Flash-Lite preview. Google targets it at high-frequency, lightweight tasks such as high-volume translation, transcription, entity extraction, document summarization and routing queries between larger models. Google has scheduled its shutdown for May 7, 2027 and recommends Gemini 3.5 Flash-Lite as the replacement.

## Pricing

- Input **$0.25** / output **$1.5** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.1-flash-lite", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.1-flash-lite', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.1-flash-lite", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.1-flash-lite", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.1 Flash-Lite is the generally available Flash-Lite model of Google's Gemini 3 series, released as stable on May 7, 2026 after a March preview. Google called it "our fastest and most cost-efficient Gemini 3 series model yet", "designed for ultra-low latency, high-volume tasks." Google has scheduled its shutdown for May 7, 2027 and names Gemini 3.5 Flash-Lite as the replacement.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | May 7, 2026 (general availability) |
| Status | Stable; shutdown scheduled for May 7, 2027, replacement Gemini 3.5 Flash-Lite |
| Based on | Gemini 3 Pro |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Always on; levels `minimal`, `low`, `medium` and `high`, default `minimal` |
| Vendor model ID | `gemini-3.1-flash-lite` |

### Key capabilities

These points come from Google's preview and GA announcements, the Gemini 3.1 Flash-Lite model card and the Gemini API and Cloud model pages.

- **Low latency at scale.** Google reports 363 output tokens per second in the model card, and 2.5x faster time to first answer token than Gemini 2.5 Flash.
- **Quality near 2.5 Flash.** The card reports 86.9% on GPQA Diamond (2.5 Flash: 82.8%) and 76.8% on MMMU-Pro (2.5 Flash: 66.7%); Google Cloud says it "aims to match Gemini 2.5 Flash performance."
- **Audio and translation.** Google's docs recommend it for transcription straight from audio files and for high-volume translation of chats, reviews and tickets.
- **Tool calling in production.** In Google's GA post, Gladly reports sub-second p95 latency for classifiers and tool calls and about 99.6% success under heavy load.

### When to use it

- High-volume translation, transcription and entity extraction.
- Classifying and routing queries to larger models, as Google's Gemini CLI does.
- Parsing, summarizing and triaging PDFs and incoming files.
- Real-time assistants where p95 latency matters, such as customer-service agents.
- Google recommends moving to Gemini 3.5 Flash-Lite before the May 2027 shutdown.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.1-flash-lite",
    messages=[{"role": "user", "content": "Translate these five customer reviews into English and tag each one as positive, neutral or negative."}],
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

Real response to "Translate 'Le colis est arrivé en retard mais le produit est parfait.' into English and label its sentiment in one word." through Chat Completions, trimmed.

```json
{
  "id": "c04d0d78-3ae4…",
  "object": "chat.completion",
  "model": "google/gemini-3.1-flash-lite",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**Translation:** The package arrived late, but the product is perfect.\n\n**Sentiment:** Mixed"
      }
    }
  ],
  "usage": {
    "completion_tokens": 19,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 24,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 43
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.25 |
| Output | $1.50 |
| Cached input (read) | $0.025 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.5 Flash Lite](/models/google/gemini-3.5-flash-lite): Google's named replacement, faster and stronger at agentic tasks
- [Gemini 3.1 Flash Lite Preview](/models/google/gemini-3.1-flash-lite-preview): the preview it replaced, now shut down
- [Gemini 2.5 Flash Lite](/models/google/gemini-2.5-flash-lite): the previous-generation Flash-Lite at a lower token price

---
Machine-readable: [`catalog/models/google/gemini-3.1-flash-lite.json`](../../../catalog/models/google/gemini-3.1-flash-lite.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.1-flash-lite
