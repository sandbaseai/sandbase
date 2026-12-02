# Google: Nano Banana 2 (Gemini 3.1 Flash Image) API: pricing, parameters and code examples

`google/gemini-3.1-flash-image` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.5 input / $3 output per 1M tokens · **Modes:** sync

Nano Banana 2 (Gemini 3.1 Flash Image) is Google's image generation and conversational image editing model in the Gemini 3 series, producing images alongside text from text, image, video and PDF input. Google positions it as the high-efficiency, low-latency counterpart to Nano Banana Pro for high-volume developer use, adding output resolutions from 0.5K to 4K, extra wide and tall aspect ratios, image search grounding and improved multilingual text rendering. Choose Nano Banana Pro for complex, precision design work.

## Pricing

- Input **$0.5** / output **$3** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.1-flash-image", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.1-flash-image', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.1-flash-image", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.1-flash-image", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `image_output`
## Details

Nano Banana 2 (Gemini 3.1 Flash Image) through Google's native Gemini `generateContent` protocol. Request and response bodies match the official Gemini API, so existing Gemini code and the `google-genai` SDK only need a new base URL and a SandBase API key.

Use it for fast, high-volume generation and editing. It is the only Nano Banana model with a 512 tier, and it supports extreme aspect ratios up to 8:1.

### Endpoint

| Use | Method and path |
|---|---|
| Generate | `POST https://api.sandbase.ai/v1beta/models/gemini-3.1-flash-image:generateContent` |
| Stream (SSE) | `POST https://api.sandbase.ai/v1beta/models/gemini-3.1-flash-image:streamGenerateContent?alt=sse` |

Authenticate with any one of `x-goog-api-key: <key>`, `Authorization: Bearer <key>`, or `?key=<key>`. The model name also works as `google/gemini-3.1-flash-image` or `models/gemini-3.1-flash-image`.

### Quick start

```bash
curl -X POST "https://api.sandbase.ai/v1beta/models/gemini-3.1-flash-image:generateContent" \
  -H "x-goog-api-key: $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "A small red paper boat floating on a calm blue pond, flat illustration, no text."}]}],
    "generationConfig": {
      "responseModalities": ["IMAGE"],
      "imageConfig": {"aspectRatio": "1:1", "imageSize": "512"}
    }
  }'
```

The image is base64 in `candidates[0].content.parts[].inlineData.data`.

With the `google-genai` Python SDK:

```python
import os
from google import genai
from google.genai import types

client = genai.Client(
    api_key=os.environ["SANDBASE_API_KEY"],
    http_options=types.HttpOptions(base_url="https://api.sandbase.ai", api_version="v1beta"),
)
resp = client.models.generate_content(
    model="gemini-3.1-flash-image",
    contents="A small red paper boat floating on a calm blue pond, flat illustration, no text.",
    config=types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="1:1", image_size="1K"),
    ),
)
for part in resp.candidates[0].content.parts:
    if part.inline_data:
        open("output.jpg", "wb").write(part.inline_data.data)
```

`api_version="v1beta"` is required. Since `google-genai` 3.0.0 the SDK defaults to `/v1`, which returns 404 here. Setting `GOOGLE_GENAI_API_VERSION=v1beta` works too.

### Fields

| Field | Values | Default | Notes |
|---|---|---|---|
| `generationConfig.responseModalities` | `["IMAGE"]` / `["TEXT", "IMAGE"]` | — | Add `TEXT` to also get a short caption. |
| `generationConfig.imageConfig.imageSize` | `512` / `1K` / `2K` / `4K` | `1K` | Sets the per-image rate. |
| `generationConfig.imageConfig.aspectRatio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` / `4:1` / `1:4` / `8:1` / `1:8` | `1:1` | For edits, omit to follow the input image. |

To edit or combine images, put them in `parts` before the instruction, either as `{"inlineData": {"mimeType": "image/jpeg", "data": "<base64>"}}` or as `{"fileData": {"mimeType": "image/png", "fileUri": "https://..."}}`. A `fileUri` must be publicly downloadable. For multi-turn edits, send earlier `user` and `model` turns back in `contents`.

### Billing

Per token, at Google's list price: input $0.50 per 1M tokens, output text $3 per 1M, output images $60 per 1M.

| Item | Tokens | Price |
|---|---|---|
| Output image, 512 | 747 | $0.0448 |
| Output image, 1K | 1120 | $0.0672 |
| Output image, 2K | 1680 | $0.1008 |
| Output image, 4K | 2520 | $0.1512 |
| Each input image | 1120 | $0.0006 |

Prompt text is usually under $0.0001. `usageMetadata` in the response is the billing basis. Requests that return an error are not charged.

### Limits

- Supported methods are `generateContent` and `streamGenerateContent` on `/v1beta` only.
- One image per request. Send parallel requests for more.
- Set client timeouts to about 300 seconds.

### Also on SandBase

Native protocol: `google/gemini-3-pro-image` (Nano Banana Pro), `google/gemini-nano-banana-2.1` (Nano Banana 2.1). Per-image `/v1/run` endpoints: `google/nano-banana-2`, `google/nano-banana-2/edit`.

---
Machine-readable: [`catalog/models/google/gemini-3.1-flash-image.json`](../../../catalog/models/google/gemini-3.1-flash-image.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.1-flash-image
