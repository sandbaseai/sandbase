# Qwen: Qwen3 VL 30B A3B Instruct API: pricing, parameters and code examples

`alibaba/qwen3-vl-30b-a3b-instruct` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.13 input / $0.52 output per 1M tokens · **Modes:** sync

Qwen3-VL 30B A3B Instruct is the mid-size Mixture-of-Experts, non-thinking edition of Alibaba's open-weight Qwen3-VL vision-language family, activating about 3 billion parameters per token. Alibaba positions it for fast responses with upgraded image and video understanding, long videos and documents, spatial awareness, object recognition, multilingual OCR and visual agents that operate GUIs. It sits between Qwen3-VL 8B and 235B A22B in size and capability.

## Pricing

- Input **$0.13** / output **$0.52** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3-vl-30b-a3b-instruct", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3-vl-30b-a3b-instruct', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3-vl-30b-a3b-instruct", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3-vl-30b-a3b-instruct", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

Qwen3-VL-30B-A3B-Instruct is the mid-size Mixture-of-Experts, non-thinking edition of Alibaba's open-weight Qwen3-VL vision-language family, released on October 4, 2025 under Apache 2.0. It activates about 3 billion of 30 billion parameters, and Model Studio says it "offers rapid response speeds and supports extremely long contexts like lengthy videos and documents." Qwen calls Qwen3-VL "the most powerful vision-language model in the Qwen series to date".

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | October 4, 2025 |
| Parameters / architecture | Mixture-of-Experts, 30B total, 3B active |
| Input | Text, images, video |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Thinking | None (Instruct edition); a separate Thinking edition exists |
| Languages | OCR in 32 languages |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3-vl-30b-a3b-instruct` |

### Key capabilities

These points come from the Qwen3-VL-30B-A3B-Instruct model card, the Qwen3-VL GitHub repository and Model Studio release notes.

- **Fast responses from a small active footprint.** Model Studio calls it the Instruct version of "the second-largest MoE model in the Qwen3-VL series" with "rapid response speeds."
- **Long videos and documents.** It handles very long inputs, with native 256K context expandable to 1M on the card.
- **2D and 3D grounding.** Model Studio cites "2D/3D visual localization" and upgraded spatial awareness and object recognition.
- **Visual agents and coding.** It shares the family's GUI-agent abilities and code generation from images and video.
- **FP8 weights.** Qwen released FP8 versions of Qwen3-VL alongside this model.

### When to use it

- Image and video understanding where latency matters more than peak accuracy.
- Long documents and videos on a lighter MoE than the 235B model.
- Object localization and spatial questions.
- For more capability, the 235B A22B model; for lower memory, the 8B dense model.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3-vl-30b-a3b-instruct",
    messages=[{"role": "user", "content": "Here is a 20-minute product demo video. List the features shown, with timestamps."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | No | It is not a reasoning model; `reasoning_tokens` is always 0. |

### Example response

Real response to "In 2 sentences, explain why a document scanner app crops and straightens a photo before running OCR." through Chat Completions, trimmed.

```json
{
  "id": "7cf0e032-63a5…",
  "object": "chat.completion",
  "model": "alibaba/qwen3-vl-30b-a3b-instruct",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "A document scanner app crops and straightens a photo to isolate the document content and remove distractions like borders, shadows, or background noise, which…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 63,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 29,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 92
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.13 |
| Output | $0.52 |

### Related models

- [Qwen3 VL 235B A22B Instruct](/models/alibaba/qwen3-vl-235b-a22b-instruct): the largest Qwen3-VL model, more capable but heavier
- [Qwen3 VL 8B Instruct](/models/alibaba/qwen3-vl-8b-instruct): the 8B dense Qwen3-VL model with lower memory needs
- [Qwen3.5-35B-A3B](/models/alibaba/qwen3.5-35b-a3b): the next-generation 3B-active model with thinking mode

---
Machine-readable: [`catalog/models/alibaba/qwen3-vl-30b-a3b-instruct.json`](../../../catalog/models/alibaba/qwen3-vl-30b-a3b-instruct.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3-vl-30b-a3b-instruct
