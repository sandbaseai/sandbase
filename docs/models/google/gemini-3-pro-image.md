# Google: Nano Banana Pro (Gemini 3 Pro Image) API: pricing, parameters and code examples

`google/gemini-3-pro-image` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $12 output per 1M tokens · **Modes:** sync

Nano Banana Pro (Gemini 3 Pro Image) is the Pro-tier image generation and editing model of Google's Gemini 3 line, using a reasoning core and producing images alongside text. Google positions it for professional work such as complex graphic design, high-fidelity product mockups and factual data visualizations that need accurate text rendering, with real-world grounding via Google Search and studio-quality visuals up to 4K. Pick Nano Banana 2 instead for faster, higher-volume generation.

## Pricing

- Input **$2** / output **$12** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3-pro-image", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3-pro-image', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3-pro-image", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3-pro-image", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `image_output`
## Details

Nano Banana Pro (Gemini 3 Pro Image) through Google's native Gemini `generateContent` protocol. Request and response bodies match the official Gemini API, so existing Gemini code and the `google-genai` SDK only need a new base URL and a SandBase API key.

Use it for posters, complex layouts and designs that need accurate text in the image. It reasons before drawing, so it is slower and costs more than Nano Banana 2.

### Endpoint

| Use | Method and path |
|---|---|
| Generate | `POST https://api.sandbase.ai/v1beta/models/gemini-3-pro-image:generateContent` |
| Stream (SSE) | `POST https://api.sandbase.ai/v1beta/models/gemini-3-pro-image:streamGenerateContent?alt=sse` |

Authenticate with any one of `x-goog-api-key: <key>`, `Authorization: Bearer <key>`, or `?key=<key>`. The model name also works as `google/gemini-3-pro-image` or `models/gemini-3-pro-image`.

### Quick start

```bash
curl -X POST "https://api.sandbase.ai/v1beta/models/gemini-3-pro-image:generateContent" \
  -H "x-goog-api-key: $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "A minimalist poster for a jazz night, with the title \"BLUE NOTE\" in bold serif type."}]}],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"],
      "imageConfig": {"aspectRatio": "3:4", "imageSize": "2K"}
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
    model="gemini-3-pro-image",
    contents="A minimalist poster for a jazz night, with the title \"BLUE NOTE\" in bold serif type.",
    config=types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="3:4", image_size="2K"),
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
| `generationConfig.imageConfig.imageSize` | `1K` / `2K` / `4K` | `1K` | Sets the per-image rate. |
| `generationConfig.imageConfig.aspectRatio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `1:1` | For edits, omit to follow the input image. |

To edit or combine images, put them in `parts` before the instruction, either as `{"inlineData": {"mimeType": "image/jpeg", "data": "<base64>"}}` or as `{"fileData": {"mimeType": "image/png", "fileUri": "https://..."}}`. A `fileUri` must be publicly downloadable. For multi-turn edits, send earlier `user` and `model` turns back in `contents`.

### Billing

Per token, at Google's list price: input $2 per 1M tokens, output text and thinking $12 per 1M, output images $120 per 1M.

| Item | Tokens | Price |
|---|---|---|
| Output image, 1K or 2K | 1120 | $0.1344 |
| Output image, 4K | 2000 | $0.24 |
| Each input image | 560 | $0.0011 |

Thinking runs on every request. One measured 1K text-to-image used 22 input, 305 thinking and 1120 image tokens, for $0.1381 in total. `usageMetadata` in the response is the billing basis. Requests that return an error are not charged.

### Limits

- Supported methods are `generateContent` and `streamGenerateContent` on `/v1beta` only.
- One image per request. Send parallel requests for more.
- Set client timeouts to about 300 seconds; 4K takes longest.

### Also on SandBase

Native protocol: `google/gemini-3.1-flash-image` (Nano Banana 2), `google/gemini-nano-banana-2.1` (Nano Banana 2.1). Per-image `/v1/run` endpoints: `google/nano-banana-pro`, `google/nano-banana-pro/edit`.

---
Machine-readable: [`catalog/models/google/gemini-3-pro-image.json`](../../../catalog/models/google/gemini-3-pro-image.json) · Store page: https://www.sandbase.ai/model/google/gemini-3-pro-image
