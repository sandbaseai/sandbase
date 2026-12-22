# Qwen: Qwen3.6 Plus API: pricing, parameters and code examples

`alibaba/qwen3.6-plus` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.325 input / $1.95 output per 1M tokens · **Modes:** sync

Qwen3.6 Plus is the Plus tier of Alibaba's Qwen3.6 series, a hosted native vision-language reasoning model released in April 2026. Alibaba reports marked gains over the Qwen3.5 series in agentic coding, front-end development and vibe coding, along with multimodal object recognition, OCR and object localization. Model Studio now lists it as a legacy model, with Qwen3.7 Plus as the recommended Plus-tier option, so it fits workloads already validated on this version.

## Pricing

- Input **$0.325** / output **$1.95** per 1M tokens (USD)
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.6-plus", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.6-plus', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.6-plus", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.6-plus", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.6-Plus is the Plus tier of Alibaba's Qwen3.6 native vision-language series, announced on April 2, 2026. Model Studio says it shows "exceptional performance on par with the current state-of-the-art models" and a significant improvement over the 3.5 series. Alibaba highlights agentic coding, front-end programming and vibe coding, plus multimodal object recognition, OCR and object localization.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | April 2, 2026 (snapshot `qwen3.6-plus-2026-04-02`) |
| Status | Listed by Model Studio under older models; Qwen3.7-Plus is the current Plus tier |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Thinking mode; chain of thought up to 81,920 tokens |
| Vendor model ID | `qwen3.6-plus` (equivalent to `qwen3.6-plus-2026-04-02`) |

### Key capabilities

These points come from the Model Studio model page and release notes.

- **Coding upgrade over Qwen3.5.** Model Studio says it is "markedly enhanced in code-related capabilities such as agentic coding, front-end programming, and Vibe coding."
- **Multimodal perception.** Alibaba reports gains in general object recognition, OCR and object localization.
- **1M-token context.** Model Studio lists a 1,000,000-token context with up to 65,536 output tokens.
- **Tools.** Function calling, structured output, web search, prefix completion and caching are supported.

### When to use it

- Workloads already tested on Qwen3.6-Plus that should keep the April 2026 behavior.
- Front-end and agentic coding with screenshots or images as input.
- OCR and object localization in images.
- For new work, Qwen3.7-Plus is Model Studio's recommended Plus-tier model.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.6-plus",
    messages=[{"role": "user", "content": "Read the text in this receipt image and return the merchant, date and total as JSON."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `presence_penalty` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` returned valid JSON, but only when the prompt contains the word "json"; without it the request returns a 400 error. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 502 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In 2-3 sentences, explain what object localization returns for an image and how it differs from image classification." through Chat Completions, trimmed.

```json
{
  "id": "956f89f8-d887…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.6-plus",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Object localization returns the spatial coordinates—typically as bounding boxes—that pinpoint exactly where specific objects appear within an image. Unlike…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 591,
    "completion_tokens_details": {
      "reasoning_tokens": 529
    },
    "prompt_tokens": 33,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 624
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.325 |
| Output | $1.95 |
| Cache write, 5-minute | $0.40625 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.7 Plus](/models/alibaba/qwen3.7-plus): the newer Plus model with GUI and mobile agent abilities and longer output
- [Qwen3.6 27B](/models/alibaba/qwen3.6-27b): the open-weight Qwen3.6 dense model
- [Qwen3.5-35B-A3B](/models/alibaba/qwen3.5-35b-a3b): an earlier, smaller open-weight Qwen3.5 model

---
Machine-readable: [`catalog/models/alibaba/qwen3.6-plus.json`](../../../catalog/models/alibaba/qwen3.6-plus.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.6-plus
