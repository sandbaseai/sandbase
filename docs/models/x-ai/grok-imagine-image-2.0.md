# Grok Imagine Image 2.0 API: pricing, parameters and code examples

`x-ai/grok-imagine-image-2.0` · image generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** sync, async

Grok Imagine Image 2.0 by xAI generates images from a prompt or edits up to 5 input images at 1K, 1.5K or 2K. Call it from this page, through /v1/run, or with the xAI Images API at SandBase.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.04**

## Call it

Modes: sync, async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-image-2.0", "prompt": "A red fox standing in fresh snow at sunrise, soft golden light, shallow depth of field"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-image-2.0', {'prompt': 'A red fox standing in fresh snow at sunrise, soft golden light, shallow depth of field'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-image-2.0", {
  "prompt": "A red fox standing in fresh snow at sunrise, soft golden light, shallow depth of field"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-image-2.0", sandbase.Params{
	"prompt": "A red fox standing in fresh snow at sunrise, soft golden light, shallow depth of field",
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
| `quality` | string |  | auto lets xAI choose (billed as low when generating, medium when editing). one of: `auto`, `low`, `medium`; default `"auto"` |
| `resolution` | string |  | Output size: 1k, 1.5k or 2k. one of: `1k`, `1.5k`, `2k`; default `"1k"` |
| `aspect_ratio` | string |  | Output aspect ratio. auto picks one from the prompt or the first input image. one of: `auto`, `1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `3:2`, `2:3`, `2:1`, `1:2`, `19.5:9`, `9:19.5` …; default `"auto"` |

## Details

[Grok Imagine Image 2.0](https://docs.x.ai/docs/models/grok-imagine-image-2.0) is xAI's current image model. It generates images from a prompt, or edits and combines up to 5 input images, at 1K, 1.5K or 2K.

Use the form on this page, call `x-ai/grok-imagine-image-2.0` through `/v1/run`, or call the xAI API below with `model: grok-imagine-image-2.0`. Both bill the same as xAI.

### Inputs

Leave `images` empty to generate from the prompt; add images to edit them.

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | What to draw, or what to change. |
| `images` | image list, up to 5 | — | Images to edit or combine. Refer to them in the prompt in order. |
| `n` | integer 1–10 | 1 | Images to generate. |
| `aspect_ratio` | `auto` / `1:1` / `16:9` / `9:16` / `4:3` / `3:4` / `3:2` / `2:3` / `2:1` / `1:2` / `19.5:9` / `9:19.5` / `20:9` / `9:20` / `21:9` / `5:2` | `auto` | Output shape. |
| `resolution` | `1k` / `1.5k` / `2k` | `1k` | Output size. |
| `quality` | `low` / `medium` / `auto` | `auto` | `auto` lets xAI choose; it bills as `low` when generating and as `medium` when editing. |

### xAI API

SandBase implements xAI's Images and Videos API under `https://api.sandbase.ai/grok/v1`. Requests and responses match [xAI's API reference](https://docs.x.ai/docs/guides/image-generations) field by field, so the xAI SDK or any OpenAI-style HTTP client works after you change the base URL and use your SandBase API key.

| | xAI | SandBase |
|---|---|---|
| Base URL | `https://api.x.ai/v1` | `https://api.sandbase.ai/grok/v1` |
| Generate | `POST /images/generations` | `POST /images/generations` |
| Edit | `POST /images/edits` | `POST /images/edits` |
| Deferred result | `GET /images/{request_id}` | `GET /images/{request_id}` |
| `model` | `grok-imagine-image-2.0` | `grok-imagine-image-2.0` |

```bash
curl https://api.sandbase.ai/grok/v1/images/generations \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A red fox standing in fresh snow at sunrise",
    "aspect_ratio": "16:9",
    "resolution": "2k",
    "quality": "medium",
    "response_format": "url"
  }'
```

To edit, post to `/images/edits` with `"image": {"url": "https://..."}` or `"images": [{"url": "..."}, ...]`. The response is `{"data": [{"url": "...", "mime_type": "image/jpeg"}], "usage": {"cost_in_usd_ticks": ...}}`, where `cost_in_usd_ticks` is the charge in units of 1/10,000,000,000 USD. `response_format` can be `url` or `b64_json`; add `"deferred": true` to get a `request_id` and fetch the result later. `output` and `storage_options` are not supported.

### Billing

Per image: $0.04, plus $0.02 for medium quality, plus $0.01 at 1.5K or $0.02 at 2K. Editing adds $0.01 per input image. Failed runs are not billed.

| Request, 1 image | 1k | 1.5k | 2k |
|---|---|---|---|
| Generate, low or auto | $0.04 | $0.05 | $0.06 |
| Generate, medium | $0.06 | $0.07 | $0.08 |
| Edit 1 image, low | $0.05 | $0.06 | $0.07 |
| Edit 1 image, medium or auto | $0.07 | $0.08 | $0.09 |

### One mode at a time

- [Grok Imagine Image 2.0 Text to Image](/models/x-ai/grok-imagine-image/2.0/text-to-image)
- [Grok Imagine Image 2.0 Edit](/models/x-ai/grok-imagine-image/2.0/edit)

### Learn more

- [xAI image generation guide](https://docs.x.ai/docs/guides/image-generations): the official request and response reference.
- [Grok Imagine Image (previous version)](/models/x-ai/grok-imagine-image): $0.02 per image.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-image-2.0.json`](../../../catalog/models/x-ai/grok-imagine-image-2.0.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-image-2.0
