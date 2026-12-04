# Qwen: Qwen2.5 VL 72B Instruct API: pricing, parameters and code examples

`alibaba/qwen2.5-vl-72b-instruct` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.25 input / $0.75 output per 1M tokens · **Modes:** sync

Qwen2.5-VL 72B Instruct is the largest instruction-tuned model in Alibaba's open-weight Qwen2.5-VL vision-language family, released in early 2025. Qwen highlights recognition of common objects and analysis of text, charts, icons and layouts in images, visual localization with bounding boxes or points, structured extraction from invoices, forms and tables, visual agent use and understanding of videos over an hour long. It predates the Qwen3-VL line and suits workloads validated on it.

## Pricing

- Input **$0.25** / output **$0.75** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen2.5-vl-72b-instruct", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen2.5-vl-72b-instruct', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen2.5-vl-72b-instruct", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen2.5-vl-72b-instruct", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`
## Details

Qwen2.5-VL-72B-Instruct is the largest instruction-tuned model in Alibaba's open-weight Qwen2.5-VL vision-language family, released in late January 2025. Qwen says it is "proficient in recognizing common objects" and "highly capable of analyzing texts, charts, icons, graphics, and layouts within images", can localize objects with bounding boxes or points, and produces structured output from invoices, forms and tables. It can also act as a visual agent and understand videos over an hour long.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | January 2025 |
| Status | Predecessor of the Qwen3-VL family |
| Parameters / architecture | 72B dense, ViT vision encoder with window attention, dynamic resolution and frame rate |
| Input | Text, images, video |
| Output | Text |
| Context window | 128,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| License | Qwen license (custom) |
| Vendor model ID | `Qwen/Qwen2.5-VL-72B-Instruct` (Hugging Face) |

### Key capabilities

These points come from the Qwen2.5-VL-72B-Instruct model card and the Qwen2.5-VL blog post.

- **Documents and OCR.** The card reports 96.4 on DocVQA (GPT-4o: 91.1), 885 on OCRBench (GPT-4o: 736) and 79.8 on CC-OCR (GPT-4o: 66.6).
- **Structured extraction.** Qwen says it "supports structured outputs" for scans of invoices, forms and tables, and gives stable JSON for coordinates and attributes.
- **Visual localization.** It localizes objects by generating bounding boxes or points.
- **Long video.** Qwen says it can "comprehend videos of over 1 hour" and pinpoint the relevant segments; it scores 73.3 on VideoMME without subtitles (GPT-4o: 71.9).
- **Visual agent.** It reasons and directs tools for computer and phone use, with 35% on AndroidWorld per the card.

### When to use it

- Invoice, form and table extraction into JSON.
- Chart, icon and layout analysis in images.
- Workloads already validated on Qwen2.5-VL.
- For new work, the Qwen3-VL models are the newer generation with longer context and stronger agents.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen2.5-vl-72b-instruct",
    messages=[{"role": "user", "content": "Extract the line items, quantities and prices from this invoice image as JSON."}],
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
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | No | It is not a reasoning model; `reasoning_tokens` is always 0. |

### Example response

Real response to "Return a JSON object with keys `vendor`, `date` and `total` for this text: 'ACME Supplies, 2025-03-14, Total due: $1,284.50'." through Chat Completions, trimmed.

```json
{
  "id": "4361db9d-fdd3…",
  "object": "chat.completion",
  "model": "alibaba/qwen2.5-vl-72b-instruct",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```json\n{\n    \"vendor\": \"ACME Supplies\",\n    \"date\": \"2025-03-14\",\n    \"total\": \"$1,284.50\"\n}\n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 46,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 64,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 110
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.25 |
| Output | $0.75 |

### Related models

- [Qwen3 VL 235B A22B Instruct](/models/alibaba/qwen3-vl-235b-a22b-instruct): the largest Qwen3-VL successor with longer context and 3D grounding
- [Qwen3 VL 8B Instruct](/models/alibaba/qwen3-vl-8b-instruct): a much smaller Qwen3-VL model
- [Qwen3 VL 30B A3B Instruct](/models/alibaba/qwen3-vl-30b-a3b-instruct): a fast Qwen3-VL MoE successor

---
Machine-readable: [`catalog/models/alibaba/qwen2.5-vl-72b-instruct.json`](../../../catalog/models/alibaba/qwen2.5-vl-72b-instruct.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen2.5-vl-72b-instruct
