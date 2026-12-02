# Google: Nano Banana 2.1 (Gemini Nano Banana 2.1) API: pricing, parameters and code examples

`google/gemini-nano-banana-2.1` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $7.5 output per 1M tokens · **Modes:** sync

Nano Banana 2.1 (Gemini Nano Banana 2.1) is Google's Flash-tier image generation and editing model, succeeding Nano Banana 2 and producing images alongside text through the native Gemini generateContent API. It improves prompt adherence, text rendering, product recontextualization and multi-turn editing consistency, supports extreme aspect ratios and 1K to 4K output, and can ground generation with Google web and image search. Pick Nano Banana Pro instead for the most demanding professional design work.

## Pricing

- Input **$1.5** / output **$7.5** per 1M tokens (USD)
- cache read multiplier: 1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-nano-banana-2.1", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-nano-banana-2.1', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-nano-banana-2.1", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-nano-banana-2.1", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `image_output`
## Details

Nano Banana 2.1 through Google's native Gemini `generateContent` protocol. Request and response bodies match the official Gemini API, so existing Gemini code and the `google-genai` SDK only need a new base URL and a SandBase API key.

It succeeds Nano Banana 2 with better prompt adherence, cleaner text rendering and steadier multi-turn edits, and has the lowest 1K image price in the Nano Banana family.

### Endpoint

| Use | Method and path |
|---|---|
| Generate | `POST https://api.sandbase.ai/v1beta/models/gemini-nano-banana-2.1:generateContent` |
| Stream (SSE) | `POST https://api.sandbase.ai/v1beta/models/gemini-nano-banana-2.1:streamGenerateContent?alt=sse` |

Authenticate with any one of `x-goog-api-key: <key>`, `Authorization: Bearer <key>`, or `?key=<key>`. The model name also works as `google/gemini-nano-banana-2.1` or `models/gemini-nano-banana-2.1`.

### Quick start

```bash
curl -X POST "https://api.sandbase.ai/v1beta/models/gemini-nano-banana-2.1:generateContent" \
  -H "x-goog-api-key: $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "A small red paper boat floating on a calm blue pond, flat illustration, no text."}]}],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"],
      "imageConfig": {"aspectRatio": "16:9", "imageSize": "1K"}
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
    model="gemini-nano-banana-2.1",
    contents="A small red paper boat floating on a calm blue pond, flat illustration, no text.",
    config=types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="16:9", image_size="1K"),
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
| `generationConfig.imageConfig.aspectRatio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` / `4:1` / `1:4` / `8:1` / `1:8` | `1:1` | For edits, omit to follow the input image. |

To edit or combine images, put them in `parts` before the instruction, either as `{"inlineData": {"mimeType": "image/jpeg", "data": "<base64>"}}` or as `{"fileData": {"mimeType": "image/png", "fileUri": "https://..."}}`. A `fileUri` must be publicly downloadable. For multi-turn edits, send earlier `user` and `model` turns back in `contents`.

### Billing

Per token, at Google's list price: input $1.50 per 1M tokens, output text $7.50 per 1M, output images $30 per 1M.

| Item | Tokens | Price |
|---|---|---|
| Output image, 1K | 1120 | $0.0336 |
| Output image, 2K | 1680 | $0.0504 |
| Output image, 4K | 3780 | $0.1134 |
| Each input image | 1120 | $0.0017 |

Measured: a 1K text-to-image cost $0.0336, and editing one input image to a 1K output cost $0.0353. `usageMetadata` in the response is the billing basis. Requests that return an error are not charged.

### Limits

- Supported methods are `generateContent` and `streamGenerateContent` on `/v1beta` only.
- One image per request. Send parallel requests for more.
- Set client timeouts to about 300 seconds.

### Also on SandBase

Native protocol: `google/gemini-3-pro-image` (Nano Banana Pro), `google/gemini-3.1-flash-image` (Nano Banana 2). Per-image `/v1/run` endpoints: `google/nano-banana-2.1`, `google/nano-banana-2.1/edit`.

---
Machine-readable: [`catalog/models/google/gemini-nano-banana-2.1.json`](../../../catalog/models/google/gemini-nano-banana-2.1.json) · Store page: https://www.sandbase.ai/model/google/gemini-nano-banana-2.1
