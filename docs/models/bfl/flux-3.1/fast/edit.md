# Flux 3.1 Fast Edit API: pricing, parameters and code examples

`bfl/flux-3.1/fast/edit` · image generation model · BFL · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.015 to $0.11 per run, depending on parameters · **Modes:** async

FLUX 3.1 Fast by Black Forest Labs edits up to 10 reference images from a text instruction, with optional bounding boxes for layout control, at 1K to 4K resolution tiers. Fast mode is tuned for volume at a lower price.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="1k" | 0.015 |
| resolution="2k" | 0.04 |
| resolution="4k" | 0.11 |

Formula: `(params.resolution ?? "1k") == "4k" ? 0.11 : (params.resolution ?? "1k") == "2k" ? 0.04 : 0.015`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bfl/flux-3.1/fast/edit", "aspect_ratio": "16:9", "bounding_boxes": [{"box": {"x_max": 0.86, "x_min": 0.68, "y_max": 0.32, "y_min": 0.05}, "description": "a small red and white striped hot-air balloon", "label": "balloon"}], "images": ["https://static.sandbase.ai/examples/e2fc191a-4545-4bfa-9027-e7b9488ad209/input/a91295a0-645f-4728-955a-93f564a57a5b.png"], "prompt": "Add a small striped hot-air balloon <balloon> in the sky, keep everything else unchanged"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bfl/flux-3.1/fast/edit', {'aspect_ratio': '16:9', 'bounding_boxes': [{'box': {'x_max': 0.86, 'x_min': 0.68, 'y_max': 0.32, 'y_min': 0.05}, 'description': 'a small red and white striped hot-air balloon', 'label': 'balloon'}], 'images': ['https://static.sandbase.ai/examples/e2fc191a-4545-4bfa-9027-e7b9488ad209/input/a91295a0-645f-4728-955a-93f564a57a5b.png'], 'prompt': 'Add a small striped hot-air balloon <balloon> in the sky, keep everything else unchanged'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bfl/flux-3.1/fast/edit", {
  "aspect_ratio": "16:9",
  "bounding_boxes": [
    {
      "box": {
        "x_max": 0.86,
        "x_min": 0.68,
        "y_max": 0.32,
        "y_min": 0.05
      },
      "description": "a small red and white striped hot-air balloon",
      "label": "balloon"
    }
  ],
  "images": [
    "https://static.sandbase.ai/examples/e2fc191a-4545-4bfa-9027-e7b9488ad209/input/a91295a0-645f-4728-955a-93f564a57a5b.png"
  ],
  "prompt": "Add a small striped hot-air balloon <balloon> in the sky, keep everything else unchanged"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bfl/flux-3.1/fast/edit", sandbase.Params{
	"aspect_ratio": "16:9",
	"bounding_boxes": []any{map[string]any{
		"box": map[string]any{
			"x_max": 0.86,
			"x_min": 0.68,
			"y_max": 0.32,
			"y_min": 0.05,
		},
		"description": "a small red and white striped hot-air balloon",
		"label": "balloon",
	}},
	"images": []any{"https://static.sandbase.ai/examples/e2fc191a-4545-4bfa-9027-e7b9488ad209/input/a91295a0-645f-4728-955a-93f564a57a5b.png"},
	"prompt": "Add a small striped hot-air balloon <balloon> in the sky, keep everything else unchanged",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `images` | array | yes | Reference image URLs or data URIs, in image 1 through image 10 order. Each must be at least 256 pixels per dimension. Oversized images are automatically downscaled to at most 4 megapixels while preserving aspect ratio.…  |
| `prompt` | string | yes | The prompt to generate an image from.  |
| `resolution` | string |  | Output resolution tier. one of: `1k`, `2k`, `4k`; default `"1k"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"jpeg"` |
| `bounding_boxes` | array |  | Optional layout, with (0, 0) at the top-left of each image: keep, move, resize or remove objects from the references, or place new ones. Name boxes in the prompt by label, e.g. `<dragon>`.  |

## Details

FLUX 3.1 Fast by Black Forest Labs edits up to 10 reference images from a text instruction, with optional bounding boxes for layout control, at 1K to 4K resolution tiers. Fast mode is tuned for volume at a lower price.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `images` | image URL[], required | — | Reference images, Image 1 to Image 10. Each side at least 256 px; images over 4 MP are downscaled. |
| `resolution` | `1k` / `2k` / `4k` | `1k` | Size tier; sets the per-image rate. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. Follows Image 1 when omitted. |
| `output_format` | `jpeg` / `png` | `jpeg` | Output file format. |
| `bounding_boxes` | object[] | — | Optional layout boxes, with (0, 0) at the top-left. Keep, move, resize or remove objects from the references, or place new ones. Each box has a `description`, an optional `label`, and edges `{x_min, y_min, x_max, y_max}` as 0-1 fractions; use `box` for a new object, or `source_image_index` + `source_box` / `target_box` to move, resize or remove one. Write `<label>` in the prompt to tie it to a box. |

### Billing

BFL's official per-image price for FLUX 3.1 Image Fast: $0.015 at 1K, $0.04 at 2K, $0.11 at 4K. Reference images are included at no extra charge. 

| Request | 1k | 2k | 4k |
|---|---|---|---|
| One image | $0.015 | $0.04 | $0.11 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear and say where it goes.
- Name a bounding box in the prompt by its label to control where that object goes.

### Limits

- One output image per request.
- Maximum output size is 4 MP.

### Also on SandBase

Other FLUX 3.1 endpoints: `bfl/flux-3.1/text-to-image`, `bfl/flux-3.1/edit`, `bfl/flux-3.1/fast/text-to-image`. Previous generation: `bfl/flux-3/text-to-image`, `bfl/flux-3/edit`.

---
Machine-readable: [`catalog/models/bfl/flux-3.1/fast/edit.json`](../../../../../catalog/models/bfl/flux-3.1/fast/edit.json) · Store page: https://www.sandbase.ai/model/bfl/flux-3.1/fast/edit
