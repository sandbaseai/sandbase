# Grok Imagine Image Edit API: pricing, parameters and code examples

`x-ai/grok-imagine-image/edit` · image generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.0187 per call · **Modes:** sync, async

Grok Imagine Image Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts - from background replacement to artistic style conversion.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0187**

## Call it

Modes: sync, async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-image/edit", "aspect_ratio": "4:3", "images": ["https://static.sandbase.ai/examples/12e4ef8c-39bf-4586-80b9-5cf39cb42bfd/input/99fa7583-5bc6-4585-a968-7bd819a04269.jpg"], "prompt": "Turn this pencil sketch into a photorealistic interior photo with a sage green sofa, oak bookshelf, a lit fireplace and soft daylight from the window, same layout", "resolution": "1k"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-image/edit', {'aspect_ratio': '4:3', 'images': ['https://static.sandbase.ai/examples/12e4ef8c-39bf-4586-80b9-5cf39cb42bfd/input/99fa7583-5bc6-4585-a968-7bd819a04269.jpg'], 'prompt': 'Turn this pencil sketch into a photorealistic interior photo with a sage green sofa, oak bookshelf, a lit fireplace and soft daylight from the window, same layout', 'resolution': '1k'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-image/edit", {
  "aspect_ratio": "4:3",
  "images": [
    "https://static.sandbase.ai/examples/12e4ef8c-39bf-4586-80b9-5cf39cb42bfd/input/99fa7583-5bc6-4585-a968-7bd819a04269.jpg"
  ],
  "prompt": "Turn this pencil sketch into a photorealistic interior photo with a sage green sofa, oak bookshelf, a lit fireplace and soft daylight from the window, same layout",
  "resolution": "1k"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-image/edit", sandbase.Params{
	"aspect_ratio": "4:3",
	"images": []any{"https://static.sandbase.ai/examples/12e4ef8c-39bf-4586-80b9-5cf39cb42bfd/input/99fa7583-5bc6-4585-a968-7bd819a04269.jpg"},
	"prompt": "Turn this pencil sketch into a photorealistic interior photo with a sage green sofa, oak bookshelf, a lit fireplace and soft daylight from the window, same layout",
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
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"jpeg"` |

## Details

Grok Imagine Image edit (standard): fast, low-cost image edits.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,000 characters. |
| `images` | image URL[] | — | Images to edit or combine, Image 1, Image 2, … |
| `resolution` | `1k` / `2k` | `1k` | Sets the per-image rate. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |
| `output_format` | `jpeg` / `png` | `jpeg` | Output file format. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). $0.02 per output image plus $0.002 per input image.

| Request | Price |
|---|---|
| 1 input image | $0.022 |
| 3 input images | $0.026 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear.

### Limits

- One output image per request.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Image](/models/x-ai/grok-imagine-image) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-image`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-image/edit.json`](../../../../catalog/models/x-ai/grok-imagine-image/edit.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-image/edit
