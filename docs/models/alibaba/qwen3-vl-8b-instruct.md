# Qwen: Qwen3 VL 8B Instruct API: pricing, parameters and code examples

`alibaba/qwen3-vl-8b-instruct` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.18 input / $0.7 output per 1M tokens · **Modes:** sync

Qwen3-VL 8B Instruct is the 8-billion-parameter dense, non-thinking edition of Alibaba's open-weight Qwen3-VL vision-language family. Alibaba notes it needs less GPU memory while keeping the series' upgraded image and video understanding, long-document and long-video handling, spatial awareness, object recognition, multilingual OCR and GUI agent abilities. Pick it for lighter multimodal deployments; the 30B A3B and 235B A22B models trade size for more capability.

## Pricing

- Input **$0.18** / output **$0.7** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3-vl-8b-instruct", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3-vl-8b-instruct', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3-vl-8b-instruct", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3-vl-8b-instruct", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

Qwen3-VL-8B-Instruct is the 8-billion-parameter dense, non-thinking edition of Alibaba's open-weight Qwen3-VL vision-language family, released on October 15, 2025 under Apache 2.0. Model Studio says it "requires less GPU memory" while keeping the series' "comprehensively upgraded image/video understanding", support for long videos and documents, spatial awareness and object recognition. Qwen calls Qwen3-VL "the most powerful vision-language model in the Qwen series to date".

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | October 15, 2025 |
| Parameters / architecture | 8B dense |
| Input | Text, images, video |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Thinking | None (Instruct edition); a separate Thinking edition exists |
| Languages | OCR in 32 languages |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3-vl-8b-instruct` |

### Key capabilities

These points come from the Qwen3-VL-8B-Instruct model card, the Qwen3-VL GitHub repository and Model Studio release notes.

- **Lower memory.** Model Studio describes it as the 8B dense Instruct model that "requires less GPU memory" than the MoE sizes.
- **Full Qwen3-VL feature set.** Qwen lists GUI agents, code from images and video, 2D and 3D grounding and long-video understanding for the family, including this size.
- **Multilingual OCR.** OCR covers 32 languages and handles low light, blur and tilt.
- **Long context.** Native 256K context, expandable to 1M on the card.

### When to use it

- Lighter multimodal deployments on a single GPU.
- Everyday image questions, captions and screenshot reading.
- OCR on photos and scans in many languages.
- For more capability, Qwen3-VL-30B-A3B or 235B-A22B.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3-vl-8b-instruct",
    messages=[{"role": "user", "content": "What does this street sign say, and what language is it in?"}],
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

Real response to "In one sentence, describe what alt text for a photo of a red bicycle leaning on a blue door should include." through Chat Completions, trimmed.

```json
{
  "id": "917db3f0-79fa…",
  "object": "chat.completion",
  "model": "alibaba/qwen3-vl-8b-instruct",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Alt text: “A red bicycle leaning against a blue door, with a white house and green lawn in the background.”"
      }
    }
  ],
  "usage": {
    "completion_tokens": 25,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 31,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 56
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.18 |
| Output | $0.70 |

### Related models

- [Qwen3 VL 30B A3B Instruct](/models/alibaba/qwen3-vl-30b-a3b-instruct): the mid-size Qwen3-VL MoE, more capable at similar speed
- [Qwen3 VL 235B A22B Instruct](/models/alibaba/qwen3-vl-235b-a22b-instruct): the largest Qwen3-VL model
- [Qwen2.5 VL 72B Instruct](/models/alibaba/qwen2.5-vl-72b-instruct): the previous-generation 72B vision model

---
Machine-readable: [`catalog/models/alibaba/qwen3-vl-8b-instruct.json`](../../../catalog/models/alibaba/qwen3-vl-8b-instruct.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3-vl-8b-instruct
