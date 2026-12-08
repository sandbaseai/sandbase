# Grok Imagine Image API: pricing, parameters and code examples

`x-ai/grok-imagine-image` · image generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.017 per call · **Modes:** sync, async

Grok Imagine Image by xAI generates images from a prompt or edits up to 5 input images, at $0.02 per image. Call it from this page, through /v1/run, or with the xAI Images API at SandBase.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.017**

## Call it

Modes: sync, async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-image", "aspect_ratio": "4:3", "n": 1, "prompt": "A close-up wildlife photo of an Atlantic puffin standing on a mossy cliff edge in Iceland, its bright orange beak holding three small silver fish, misty sea behind, soft overcast light", "resolution": "1k"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-image', {'aspect_ratio': '4:3', 'n': 1, 'prompt': 'A close-up wildlife photo of an Atlantic puffin standing on a mossy cliff edge in Iceland, its bright orange beak holding three small silver fish, misty sea behind, soft overcast light', 'resolution': '1k'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-image", {
  "aspect_ratio": "4:3",
  "n": 1,
  "prompt": "A close-up wildlife photo of an Atlantic puffin standing on a mossy cliff edge in Iceland, its bright orange beak holding three small silver fish, misty sea behind, soft overcast light",
  "resolution": "1k"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-image", sandbase.Params{
	"aspect_ratio": "4:3",
	"n": 1,
	"prompt": "A close-up wildlife photo of an Atlantic puffin standing on a mossy cliff edge in Iceland, its bright orange beak holding three small silver fish, misty sea behind, soft overcast light",
	"resolution": "1k",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `n` | integer |  | Images to generate (1-10). Each image is billed. default `1`; range 1–10 |
| `images` | array |  | Up to 5 images to edit or combine (upload or public HTTPS URL). Leave empty to generate from the prompt.  |
| `prompt` | string | yes | Describe the image, or the change to make to the input images.  |
| `resolution` | string |  | Output size: 1k or 2k. one of: `1k`, `2k`; default `"1k"` |
| `aspect_ratio` | string |  | Output aspect ratio. auto picks one from the prompt or the first input image. one of: `auto`, `1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `3:2`, `2:3`, `2:1`, `1:2`, `19.5:9`, `9:19.5` …; default `"auto"` |

## Details

Grok Imagine Image is xAI's previous image model, at $0.02 per image. It generates images from a prompt, or edits and combines up to 5 input images. For better quality and 1.5K output, use [Grok Imagine Image 2.0](/models/x-ai/grok-imagine-image-2.0).

### Two ways to call it

This model takes two protocols. Each one has its own request and response format; do not mix them.

| | SandBase API | xAI API |
|---|---|---|
| Endpoint | `POST https://api.sandbase.ai/v1/run` | `POST https://api.sandbase.ai/grok/v1/images/generations` (generate) or `/images/edits` (edit) |
| `model` | `x-ai/grok-imagine-image` | `grok-imagine-image` |
| Request | SandBase format: the fields in the SandBase API section below, image URLs as strings: `"images": ["https://..."]` | xAI format, as in [xAI's API reference](https://docs.x.ai/docs/guides/image-generations): images as objects: `"image": {"url": "https://..."}` or `"images": [{"url": "..."}]` |
| Response | SandBase format: `{"id": "...", "status": "pending"}`, then poll `GET /v1/generations/{id}` for `outputs[].url` | xAI format: `{"data": [{"url": "...", "mime_type": "image/jpeg"}], "usage": {"cost_in_usd_ticks": ...}}` |
| Best for | The form on this page, and one request format for every SandBase model | Code already written for xAI: change the base URL to `https://api.sandbase.ai/grok/v1` and use your SandBase API key |

Both use your SandBase API key (`Authorization: Bearer $SANDBASE_API_KEY`). The SandBase API bills 85% of xAI's price (15% off); the xAI API bills xAI's price.

### SandBase API

`POST https://api.sandbase.ai/v1/run` with `"model": "x-ai/grok-imagine-image"` and the fields below at the top level of the JSON body. Leave `images` empty to generate from the prompt; add images to edit them. The form on this page sends the same request.

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | What to draw, or what to change. |
| `images` | list of image URLs (strings), up to 5 | — | Images to edit or combine. |
| `n` | integer 1–10 | 1 | Images to generate. |
| `aspect_ratio` | `auto` / `1:1` / `16:9` / `9:16` / `4:3` / `3:4` / `3:2` / `2:3` / `2:1` / `1:2` / `19.5:9` / `9:19.5` / `20:9` / `9:20` / `21:9` / `5:2` | `auto` | Output shape. |
| `resolution` | `1k` / `2k` | `1k` | Output size; the price is the same. |

#### Example

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "x-ai/grok-imagine-image", "prompt": "A red fox standing in fresh snow at sunrise", "n": 2, "aspect_ratio": "16:9"}'
```

The response is `{"id": "...", "status": "pending", "model": "x-ai/grok-imagine-image"}`. Poll `GET https://api.sandbase.ai/v1/generations/{id}` every 2 to 5 seconds until `status` is `completed` or `failed`:

```json
{"id": "...", "status": "completed", "model": "x-ai/grok-imagine-image", "outputs": [{"content_type": "image/jpeg", "url": "https://media.cloudflarestorages.net/files/.../0.jpg"}]}
```

### xAI API

Requests and responses follow [xAI's API reference](https://docs.x.ai/docs/guides/image-generations) field by field, so the xAI SDK and existing xAI code work after changing the base URL. Use xAI's field names and formats here, not the SandBase fields above.

| | xAI | SandBase |
|---|---|---|
| Base URL | `https://api.x.ai/v1` | `https://api.sandbase.ai/grok/v1` |
| Generate | `POST /images/generations` | `POST /images/generations` |
| Edit | `POST /images/edits` | `POST /images/edits` |
| Deferred result | `GET /images/{request_id}` | `GET /images/{request_id}` |
| model | `grok-imagine-image` | `grok-imagine-image` |

```bash
curl https://api.sandbase.ai/grok/v1/images/edits \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "grok-imagine-image", "prompt": "Turn this photo into a watercolor painting", "image": {"url": "https://example.com/photo.jpg"}, "response_format": "url"}'
```

The response is xAI's, unchanged:

```json
{"data": [{"url": "https://...", "mime_type": "image/jpeg"}], "usage": {"cost_in_usd_ticks": 220000000}}
```

`cost_in_usd_ticks` is the charge in units of 1/10,000,000,000 USD. `response_format` is `url` or `b64_json`; with `"deferred": true` the response is `{"request_id": "..."}` and the result comes from `GET /grok/v1/images/{request_id}`.

`quality` and `resolution: 1.5k` are only available on Grok Imagine Image 2.0 and return 400 here, as they do at xAI. `output` and `storage_options` are not supported. Media can be public HTTPS or `data:` URLs.

### Billing

The prices below are xAI's and apply to the xAI API (`/grok/v1`). The SandBase API (`/v1/run`) charges 85% of them (15% off). $0.02 per image. Editing adds $0.002 per input image. Failed runs are not billed.

| Request | Price |
|---|---|
| Generate 1 image | $0.02 |
| Generate 4 images | $0.08 |
| Edit 1 input image | $0.022 |

### One mode at a time

This SandBase API model takes one mode:

- [Grok Imagine Image Edit](/models/x-ai/grok-imagine-image/edit)

### Learn more

- [xAI image generation guide](https://docs.x.ai/docs/guides/image-generations): the official request and response reference for the xAI API.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-image.json`](../../../catalog/models/x-ai/grok-imagine-image.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-image
