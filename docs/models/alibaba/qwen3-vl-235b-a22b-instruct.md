# Qwen: Qwen3 VL 235B A22B Instruct API: pricing, parameters and code examples

`alibaba/qwen3-vl-235b-a22b-instruct` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.4 input / $1.6 output per 1M tokens · **Modes:** sync

Qwen3-VL 235B A22B Instruct is the largest Mixture-of-Experts model in Alibaba's open-weight Qwen3-VL vision-language family, in its non-thinking Instruct edition, released in September 2025. Qwen positions it for visual agents that operate PC and mobile GUIs, generating HTML, CSS or diagrams from images and video, 2D and 3D grounding, long-video understanding and OCR in 32 languages. Choose it for direct answers; a separate Thinking edition targets multimodal STEM reasoning.

## Pricing

- Input **$0.4** / output **$1.6** per 1M tokens (USD)
- cache read multiplier: 1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3-vl-235b-a22b-instruct", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3-vl-235b-a22b-instruct', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3-vl-235b-a22b-instruct", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3-vl-235b-a22b-instruct", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

Qwen3-VL-235B-A22B-Instruct is the largest Mixture-of-Experts model in Alibaba's open-weight Qwen3-VL vision-language family, released on September 23, 2025 under Apache 2.0 in its non-thinking Instruct edition. Qwen calls Qwen3-VL "the most powerful vision-language model in the Qwen series to date" at launch. Model Studio describes it as "comprehensively upgraded in areas such as visual coding and spatial perception", with ultra-long video understanding and a major OCR upgrade.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | September 23, 2025 |
| Parameters / architecture | Mixture-of-Experts, 235B total, 22B active; Interleaved-MRoPE, DeepStack and text-timestamp alignment |
| Input | Text, images, video |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 16,384 tokens per request (`max_tokens`) |
| Thinking | None (Instruct edition); a separate Thinking edition exists |
| Languages | OCR in 32 languages |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3-vl-235b-a22b-instruct` |

### Key capabilities

These points come from the Qwen3-VL-235B-A22B-Instruct model card, the Qwen3-VL GitHub repository and Model Studio release notes.

- **Visual agents.** Qwen says it "operates PC/mobile GUIs": it recognizes elements, understands functions, invokes tools and completes tasks.
- **Visual coding.** It generates Draw.io diagrams and HTML, CSS and JavaScript from images and videos.
- **Spatial perception.** Qwen reports stronger 2D grounding and new 3D grounding, judging object positions, viewpoints and occlusions.
- **Long context and video.** Native 256K context, expandable to 1M, for books and hours-long video "with full recall and second-level indexing."
- **OCR.** Expanded to 32 languages (from 19), handling low light, blur and tilt better, with better long-document structure parsing.

### When to use it

- The most capable Qwen3-VL model for GUI agents and complex visual tasks.
- Turning screenshots, mockups or videos into front-end code or diagrams.
- Long-video and long-document analysis.
- Direct answers without visible reasoning; for multimodal STEM reasoning, Qwen offers the separate Thinking edition.
- For newer results, Qwen says Qwen3.5 outperforms the Qwen3-VL models.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3-vl-235b-a22b-instruct",
    messages=[{"role": "user", "content": "Convert this whiteboard photo of a system diagram into a Draw.io XML file."}],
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

Real response to "In 3 short lines, list what information a model needs to place a bounding box around an object and what the four numbers mean." through Chat Completions, trimmed.

```json
{
  "id": "787b095c-2049…",
  "object": "chat.completion",
  "model": "alibaba/qwen3-vl-235b-a22b-instruct",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. The model needs the object’s class, location, and dimensions within the image.\n2. The four numbers represent: [x_min, y_min, x_max, y_max] — top-left and…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 65,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 35,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 100
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.40 |
| Output | $1.60 |
| Cached input (read) | $0.40 |

### Related models

- [Qwen3 VL 30B A3B Instruct](/models/alibaba/qwen3-vl-30b-a3b-instruct): the mid-size Qwen3-VL MoE with 3B active parameters and faster responses
- [Qwen3 VL 8B Instruct](/models/alibaba/qwen3-vl-8b-instruct): the 8B dense Qwen3-VL model for lighter deployments
- [Qwen3.5-35B-A3B](/models/alibaba/qwen3.5-35b-a3b): a later native vision-language model that Qwen says outperforms Qwen3-VL

---
Machine-readable: [`catalog/models/alibaba/qwen3-vl-235b-a22b-instruct.json`](../../../catalog/models/alibaba/qwen3-vl-235b-a22b-instruct.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3-vl-235b-a22b-instruct
