# Midjourney V8.2 Upload Paint API: pricing, parameters and code examples

`midjourney/midjourney-v8.2/upload-paint` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.133 per run, depending on parameters · **Modes:** async

Midjourney V8.2 Upload Paint repaints a masked region of an uploaded image from a prompt, and can extend it on a larger canvas.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.133 |

Formula: `0.133`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v8.2/upload-paint", "canvas": {"height": 1024, "width": 1024}, "image": "https://static.sandbase.ai/examples/e187a17a-f554-482f-b22a-35d6bdba6007/input/60bdffd8-f03c-49b0-a7de-28c4437cfa54.png", "img_pos": {"height": 1024, "width": 1024, "x": 0, "y": 0}, "mask": {"areas": [{"height": 1024, "points": [312, 120, 712, 120, 712, 520, 312, 520], "width": 1024}]}, "prompt": "A large abstract canvas painting in deep blue and gold hanging on the wall"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.2/upload-paint', {'canvas': {'height': 1024, 'width': 1024}, 'image': 'https://static.sandbase.ai/examples/e187a17a-f554-482f-b22a-35d6bdba6007/input/60bdffd8-f03c-49b0-a7de-28c4437cfa54.png', 'img_pos': {'height': 1024, 'width': 1024, 'x': 0, 'y': 0}, 'mask': {'areas': [{'height': 1024, 'points': [312, 120, 712, 120, 712, 520, 312, 520], 'width': 1024}]}, 'prompt': 'A large abstract canvas painting in deep blue and gold hanging on the wall'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v8.2/upload-paint", {
  "canvas": {
    "height": 1024,
    "width": 1024
  },
  "image": "https://static.sandbase.ai/examples/e187a17a-f554-482f-b22a-35d6bdba6007/input/60bdffd8-f03c-49b0-a7de-28c4437cfa54.png",
  "img_pos": {
    "height": 1024,
    "width": 1024,
    "x": 0,
    "y": 0
  },
  "mask": {
    "areas": [
      {
        "height": 1024,
        "points": [
          312,
          120,
          712,
          120,
          712,
          520,
          312,
          520
        ],
        "width": 1024
      }
    ]
  },
  "prompt": "A large abstract canvas painting in deep blue and gold hanging on the wall"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v8.2/upload-paint", sandbase.Params{
	"canvas": map[string]any{
		"height": 1024,
		"width": 1024,
	},
	"image": "https://static.sandbase.ai/examples/e187a17a-f554-482f-b22a-35d6bdba6007/input/60bdffd8-f03c-49b0-a7de-28c4437cfa54.png",
	"img_pos": map[string]any{
		"height": 1024,
		"width": 1024,
		"x": 0,
		"y": 0,
	},
	"mask": map[string]any{
		"areas": []any{map[string]any{
			"height": 1024,
			"points": []any{312, 120, 712, 120, 712, 520, 312, 520},
			"width": 1024,
		}},
	},
	"prompt": "A large abstract canvas painting in deep blue and gold hanging on the wall",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mask` | object | yes | Region to repaint. Either `areas` (polygons in source-image pixels) or `url` (black-and-white image the same size as the source; white = repaint).  |
| `image` | string | yes | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable.  |
| `canvas` | object | yes | Output canvas size in pixels. Area outside the placed image is generated from the prompt (outpaint); a smaller canvas crops the image.  |
| `prompt` | string | yes | What to paint in the masked area and the empty canvas.  |
| `img_pos` | object | yes | Where the source image sits on the canvas. width/height must keep the source image's aspect ratio; x/y are the top-left offset.  |

## Details

Midjourney V8.2 Upload Paint repaints a masked region of an uploaded image from a prompt, and can extend it on a larger canvas.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable. |
| `prompt` | string, required | — | Up to 8,100 characters. What to paint in the masked area and the empty canvas. |
| `canvas` | object, required | — | Output canvas size in pixels. Area outside the placed image is generated from the prompt (outpaint); a smaller canvas crops the image. |
| `img_pos` | object, required | — | Where the source image sits on the canvas. width/height must keep the source image's aspect ratio; x/y are the top-left offset. |
| `mask` | object, required | — | Region to repaint. Either `areas` (polygons in source-image pixels) or `url` (black-and-white image the same size as the source; white = repaint). |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.133 |

Failed runs are not charged.

### Prompting

- The image URL must be public and load within about 10 seconds; images hosted outside fast CDNs often fail.
- `img_pos` must keep the uploaded image's aspect ratio. Mask coordinates are in source-image pixels.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v8.2`: Midjourney V8.2
- `midjourney/midjourney-v8.2/variation`: Midjourney V8.2 Variation
- `midjourney/midjourney-v8.2/remix`: Midjourney V8.2 Remix
- `midjourney/midjourney-v8.2/edit`: Midjourney V8.2 Canvas Edit
- `midjourney/midjourney-v8.2/retexture`: Midjourney V8.2 Retexture
- `midjourney/midjourney-v8.2/remove-bg`: Midjourney V8.2 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.2/upload-paint.json`](../../../../catalog/models/midjourney/midjourney-v8.2/upload-paint.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.2/upload-paint
