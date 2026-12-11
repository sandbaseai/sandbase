# Midjourney V8.1 Canvas Edit API: pricing, parameters and code examples

`midjourney/midjourney-v8.1/edit` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.133 per run, depending on parameters · **Modes:** async

Midjourney V8.1 Canvas Edit places an earlier Midjourney V8.1 image on a canvas and repaints masked or empty areas from a prompt.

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
  -d '{"model": "midjourney/midjourney-v8.1/edit", "canvas": {"height": 1024, "width": 1024}, "img_pos": {"height": 1024, "width": 1024, "x": 0, "y": 0}, "mask": {"areas": [{"height": 1024, "points": [200, 380, 620, 380, 620, 760, 200, 760], "width": 1024}]}, "prediction_id": "9d703f9e-1d2e-4404-843d-5ea0c6ad7f90", "prompt": "A rustic sourdough loaf and a bread knife on the cutting board"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.1/edit', {'canvas': {'height': 1024, 'width': 1024}, 'img_pos': {'height': 1024, 'width': 1024, 'x': 0, 'y': 0}, 'mask': {'areas': [{'height': 1024, 'points': [200, 380, 620, 380, 620, 760, 200, 760], 'width': 1024}]}, 'prediction_id': '9d703f9e-1d2e-4404-843d-5ea0c6ad7f90', 'prompt': 'A rustic sourdough loaf and a bread knife on the cutting board'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v8.1/edit", {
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
          200,
          380,
          620,
          380,
          620,
          760,
          200,
          760
        ],
        "width": 1024
      }
    ]
  },
  "prediction_id": "9d703f9e-1d2e-4404-843d-5ea0c6ad7f90",
  "prompt": "A rustic sourdough loaf and a bread knife on the cutting board"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v8.1/edit", sandbase.Params{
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
			"points": []any{200, 380, 620, 380, 620, 760, 200, 760},
			"width": 1024,
		}},
	},
	"prediction_id": "9d703f9e-1d2e-4404-843d-5ea0c6ad7f90",
	"prompt": "A rustic sourdough loaf and a bread knife on the cutting board",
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
| `prediction_id` | string | yes | ID of a completed Midjourney V8.1 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source.  |

## Details

Midjourney V8.1 Canvas Edit places an earlier Midjourney V8.1 image on a canvas and repaints masked or empty areas from a prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 1,024 characters. What to paint in the masked area and the empty canvas. |
| `prediction_id` | string, required | — | ID of a completed Midjourney V8.1 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source. |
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

- `prediction_id` is the `id` of a completed prediction of: `midjourney/midjourney-v8.1`, `midjourney/midjourney-v8.1/variation`, `midjourney/midjourney-v8.1/remix`, `midjourney/midjourney-v8.1/edit`. It must belong to your organization.
- `image_number` picks one of the 4 images of that result (0-3).
- `img_pos` must keep the source aspect ratio. Same size as `canvas` = repaint inside the mask; smaller = also extend outward.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v8.1`: Midjourney V8.1
- `midjourney/midjourney-v8.1/variation`: Midjourney V8.1 Variation
- `midjourney/midjourney-v8.1/remix`: Midjourney V8.1 Remix
- `midjourney/midjourney-v8.1/retexture`: Midjourney V8.1 Retexture
- `midjourney/midjourney-v8.1/upload-paint`: Midjourney V8.1 Upload Paint
- `midjourney/midjourney-v8.1/remove-bg`: Midjourney V8.1 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.1/edit.json`](../../../../catalog/models/midjourney/midjourney-v8.1/edit.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.1/edit
