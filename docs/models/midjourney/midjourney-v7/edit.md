# Midjourney V7 Canvas Edit API: pricing, parameters and code examples

`midjourney/midjourney-v7/edit` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.133 per run, depending on parameters · **Modes:** async

Midjourney V7 Canvas Edit places an earlier Midjourney V7 image on a canvas and repaints masked or empty areas from a prompt.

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
  -d '{"model": "midjourney/midjourney-v7/edit", "canvas": {"height": 1024, "width": 1024}, "img_pos": {"height": 1024, "width": 1024, "x": 0, "y": 0}, "mask": {"areas": [{"height": 1024, "points": [250, 260, 780, 260, 780, 640, 250, 640], "width": 1024}]}, "prediction_id": "23c6b4fd-15a5-45d4-808b-bfa83ed8a74f", "prompt": "A large colourful abstract sculpture made of bent steel ribbons"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7/edit', {'canvas': {'height': 1024, 'width': 1024}, 'img_pos': {'height': 1024, 'width': 1024, 'x': 0, 'y': 0}, 'mask': {'areas': [{'height': 1024, 'points': [250, 260, 780, 260, 780, 640, 250, 640], 'width': 1024}]}, 'prediction_id': '23c6b4fd-15a5-45d4-808b-bfa83ed8a74f', 'prompt': 'A large colourful abstract sculpture made of bent steel ribbons'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v7/edit", {
  "canvas": {
    "height": 1024,
    "width": 1024
  },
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
          250,
          260,
          780,
          260,
          780,
          640,
          250,
          640
        ],
        "width": 1024
      }
    ]
  },
  "prediction_id": "23c6b4fd-15a5-45d4-808b-bfa83ed8a74f",
  "prompt": "A large colourful abstract sculpture made of bent steel ribbons"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v7/edit", sandbase.Params{
	"canvas": map[string]any{
		"height": 1024,
		"width": 1024,
	},
	"img_pos": map[string]any{
		"height": 1024,
		"width": 1024,
		"x": 0,
		"y": 0,
	},
	"mask": map[string]any{
		"areas": []any{map[string]any{
			"height": 1024,
			"points": []any{250, 260, 780, 260, 780, 640, 250, 640},
			"width": 1024,
		}},
	},
	"prediction_id": "23c6b4fd-15a5-45d4-808b-bfa83ed8a74f",
	"prompt": "A large colourful abstract sculpture made of bent steel ribbons",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mask` | object |  | Region to repaint. Either `areas` (polygons in source-image pixels) or `url` (black-and-white image the same size as the source; white = repaint). Omit to regenerate only the area outside the placed image.  |
| `canvas` | object | yes | Output canvas size in pixels. Area outside the placed image is generated from the prompt (outpaint); a smaller canvas crops the image.  |
| `prompt` | string | yes | What to paint in the masked area and the empty canvas.  |
| `img_pos` | object | yes | Where the source image sits on the canvas. width/height must keep the source image's aspect ratio; x/y are the top-left offset.  |
| `image_number` | integer |  | Which image of the source prediction to use (0-3). default `0`; range 0–3 |
| `prediction_id` | string | yes | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source.  |

## Details

Midjourney V7 Canvas Edit places an earlier Midjourney V7 image on a canvas and repaints masked or empty areas from a prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,192 characters. What to paint in the masked area and the empty canvas. |
| `prediction_id` | string, required | — | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source. |
| `image_number` | integer 0-3 | `0` | Which image of the source prediction to use (0-3). |
| `canvas` | object, required | — | Output canvas size in pixels. Area outside the placed image is generated from the prompt (outpaint); a smaller canvas crops the image. |
| `img_pos` | object, required | — | Where the source image sits on the canvas. width/height must keep the source image's aspect ratio; x/y are the top-left offset. |
| `mask` | object | — | Region to repaint. Either `areas` (polygons in source-image pixels) or `url` (black-and-white image the same size as the source; white = repaint). Omit to regenerate only the area outside the placed image. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.133 |

Failed runs are not charged.

### Prompting

- `prediction_id` is the `id` of a completed prediction of: `midjourney/midjourney-v7`, `midjourney/midjourney-v7/variation`, `midjourney/midjourney-v7/remix`, `midjourney/midjourney-v7/edit`, `midjourney/midjourney-v7/pan`, `midjourney/midjourney-v7/outpaint`. It must belong to your organization.
- `image_number` picks one of the 4 images of that result (0-3).
- `img_pos` must keep the source aspect ratio. Same size as `canvas` = repaint inside the mask; smaller = also extend outward.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v7`: Midjourney V7
- `midjourney/midjourney-v7/variation`: Midjourney V7 Variation
- `midjourney/midjourney-v7/remix`: Midjourney V7 Remix
- `midjourney/midjourney-v7/retexture`: Midjourney V7 Retexture
- `midjourney/midjourney-v7/upload-paint`: Midjourney V7 Upload Paint
- `midjourney/midjourney-v7/remove-bg`: Midjourney V7 Remove Background
- `midjourney/midjourney-v7/upscale`: Midjourney V7 Upscale
- `midjourney/midjourney-v7/enhance`: Midjourney V7 Enhance

---
Machine-readable: [`catalog/models/midjourney/midjourney-v7/edit.json`](../../../../catalog/models/midjourney/midjourney-v7/edit.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7/edit
