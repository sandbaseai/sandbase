# Flux 3.1 Fast Text to Image API: pricing, parameters and code examples

`bfl/flux-3.1/fast/text-to-image` · image generation model · BFL · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.015 to $0.11 per run, depending on parameters · **Modes:** async

FLUX 3.1 Fast by Black Forest Labs generates images from a text prompt, with optional bounding boxes for layout control, at 1K to 4K resolution tiers. Fast mode is tuned for volume at a lower price.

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
  -d '{"model": "bfl/flux-3.1/fast/text-to-image", "aspect_ratio": "16:9", "bounding_boxes": [{"box": {"x_max": 0.75, "x_min": 0.3, "y_max": 0.55, "y_min": 0.05}, "description": "a large red umbrella", "label": "umbrella"}, {"box": {"x_max": 0.66, "x_min": 0.42, "y_max": 0.95, "y_min": 0.45}, "description": "a red fox sitting, looking at the camera", "label": "fox"}], "prompt": "A red fox <fox> sits under a red umbrella <umbrella> on a rainy cobblestone street at dusk, cinematic photograph"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bfl/flux-3.1/fast/text-to-image', {'aspect_ratio': '16:9', 'bounding_boxes': [{'box': {'x_max': 0.75, 'x_min': 0.3, 'y_max': 0.55, 'y_min': 0.05}, 'description': 'a large red umbrella', 'label': 'umbrella'}, {'box': {'x_max': 0.66, 'x_min': 0.42, 'y_max': 0.95, 'y_min': 0.45}, 'description': 'a red fox sitting, looking at the camera', 'label': 'fox'}], 'prompt': 'A red fox <fox> sits under a red umbrella <umbrella> on a rainy cobblestone street at dusk, cinematic photograph'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bfl/flux-3.1/fast/text-to-image", {
  "aspect_ratio": "16:9",
  "bounding_boxes": [
    {
      "box": {
        "x_max": 0.75,
        "x_min": 0.3,
        "y_max": 0.55,
        "y_min": 0.05
      },
      "description": "a large red umbrella",
      "label": "umbrella"
    },
    {
      "box": {
        "x_max": 0.66,
        "x_min": 0.42,
        "y_max": 0.95,
        "y_min": 0.45
      },
      "description": "a red fox sitting, looking at the camera",
      "label": "fox"
    }
  ],
  "prompt": "A red fox <fox> sits under a red umbrella <umbrella> on a rainy cobblestone street at dusk, cinematic photograph"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bfl/flux-3.1/fast/text-to-image", sandbase.Params{
	"aspect_ratio": "16:9",
	"bounding_boxes": []any{map[string]any{
		"box": map[string]any{
			"x_max": 0.75,
			"x_min": 0.3,
			"y_max": 0.55,
			"y_min": 0.05,
		},
		"description": "a large red umbrella",
		"label": "umbrella",
	}, map[string]any{
		"box": map[string]any{
			"x_max": 0.66,
			"x_min": 0.42,
			"y_max": 0.95,
			"y_min": 0.45,
		},
		"description": "a red fox sitting, looking at the camera",
		"label": "fox",
	}},
	"prompt": "A red fox <fox> sits under a red umbrella <umbrella> on a rainy cobblestone street at dusk, cinematic photograph",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | The prompt to generate an image from.  |
| `resolution` | string |  | Output resolution tier. one of: `1k`, `2k`, `4k`; default `"1k"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"jpeg"` |
| `bounding_boxes` | array |  | Optional layout: draw each described object inside its box. Box edges are fractions of the image size, with (0, 0) at the top-left. Name boxes in the prompt by label, e.g. `A red fox <fox> sits under a red umbrella…  |

## Details

FLUX 3.1 Fast by Black Forest Labs generates images from a text prompt, with optional bounding boxes for layout control, at 1K to 4K resolution tiers. Fast mode is tuned for volume at a lower price.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `resolution` | `1k` / `2k` / `4k` | `1k` | Size tier; sets the per-image rate. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |
| `output_format` | `jpeg` / `png` | `jpeg` | Output file format. |
| `bounding_boxes` | object[] | — | Optional layout boxes, with (0, 0) at the top-left. Place objects in given regions. Each box has a `description`, an optional `label`, and edges `{x_min, y_min, x_max, y_max}` as 0-1 fractions; Write `<label>` in the prompt to tie it to a box. |

### Billing

BFL's official per-image price for FLUX 3.1 Image Fast: $0.015 at 1K, $0.04 at 2K, $0.11 at 4K. 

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

Other FLUX 3.1 endpoints: `bfl/flux-3.1/text-to-image`, `bfl/flux-3.1/edit`, `bfl/flux-3.1/fast/edit`. Previous generation: `bfl/flux-3/text-to-image`, `bfl/flux-3/edit`.

---
Machine-readable: [`catalog/models/bfl/flux-3.1/fast/text-to-image.json`](../../../../../catalog/models/bfl/flux-3.1/fast/text-to-image.json) · Store page: https://www.sandbase.ai/model/bfl/flux-3.1/fast/text-to-image
