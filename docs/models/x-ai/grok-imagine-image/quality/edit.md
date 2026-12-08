# Grok Imagine Image Quality Edit API: pricing, parameters and code examples

`x-ai/grok-imagine-image/quality/edit` · image generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.0595 per call · **Modes:** async

Grok Imagine Image Quality Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts - from background replacement to artistic style conversion.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0595**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-image/quality/edit", "images": ["https://static.sandbase.ai/examples/928492e1-815b-41fa-9fec-7b41eb99eac4/input/cc0bdefe-c505-4d9d-b0c8-82605baa2638.jpg"], "prompt": "Relight this photo as a stormy night: the brass lantern is the only warm light on his face, rain streaks, dark blue sky with a lighthouse beam behind him; keep his face and clothes the same", "resolution": "1k"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-image/quality/edit', {'images': ['https://static.sandbase.ai/examples/928492e1-815b-41fa-9fec-7b41eb99eac4/input/cc0bdefe-c505-4d9d-b0c8-82605baa2638.jpg'], 'prompt': 'Relight this photo as a stormy night: the brass lantern is the only warm light on his face, rain streaks, dark blue sky with a lighthouse beam behind him; keep his face and clothes the same', 'resolution': '1k'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-image/quality/edit", {
  "images": [
    "https://static.sandbase.ai/examples/928492e1-815b-41fa-9fec-7b41eb99eac4/input/cc0bdefe-c505-4d9d-b0c8-82605baa2638.jpg"
  ],
  "prompt": "Relight this photo as a stormy night: the brass lantern is the only warm light on his face, rain streaks, dark blue sky with a lighthouse beam behind him; keep his face and clothes the same",
  "resolution": "1k"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-image/quality/edit", sandbase.Params{
	"images": []any{"https://static.sandbase.ai/examples/928492e1-815b-41fa-9fec-7b41eb99eac4/input/cc0bdefe-c505-4d9d-b0c8-82605baa2638.jpg"},
	"prompt": "Relight this photo as a stormy night: the brass lantern is the only warm light on his face, rain streaks, dark blue sky with a lighthouse beam behind him; keep his face and clothes the same",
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
| `images` | array |  | List of URLs of the images to edit. A maximum of 3 images are supported.  |
| `prompt` | string | yes | Text description of the desired image.  |
| `resolution` | string |  | Resolution of the generated image. `1k` for standard resolution, `2k` for high resolution. one of: `1k`, `2k`; default `"1k"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |

## Details

Grok Imagine Image Quality Edit now runs on [Grok Imagine Image 2.0](/models/x-ai/grok-imagine-image-2.0), xAI's current image model, at medium quality. The earlier Quality model was a preview that xAI replaced with Image 2.0. Requests keep the same fields; there is nothing to change in your code.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,000 characters. |
| `images` | image URL[], up to 5 | — | Images to edit or combine, Image 1, Image 2, … |
| `resolution` | `1k` / `2k` | `1k` | Sets the per-image rate. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. `5:4` and `4:5` are sent as `4:3` and `3:4`, the closest shapes Image 2.0 supports. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). xAI's price for Image 2.0 editing at medium quality: $0.06 per output image at 1K and $0.08 at 2K, plus $0.01 per input image.

| Request | 1k | 2k |
|---|---|---|
| 1 input image | $0.07 | $0.09 |
| 3 input images | $0.09 | $0.11 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear.

### Limits

- One output image per request.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Image 2.0](/models/x-ai/grok-imagine-image-2.0) takes generation and editing in one model, with every quality level and 1.5K, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-image-2.0`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-image/quality/edit.json`](../../../../../catalog/models/x-ai/grok-imagine-image/quality/edit.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-image/quality/edit
