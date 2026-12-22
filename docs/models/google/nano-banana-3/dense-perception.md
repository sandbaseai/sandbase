# Nano Banana 3 Dense Perception API: pricing, parameters and code examples

`google/nano-banana-3/dense-perception` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0336 to $0.3402 per run, depending on parameters · **Modes:** async

Nano Banana 3 Dense Perception turns an image into a pixel-aligned instance segmentation map, depth map or surface normal map with Google's Nano Banana 3.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="1k" | 0.0336 |
| resolution="2k" | 0.0504 |
| resolution="4k" | 0.113 |
| resolution="8k" | 0.3402 |

Formula: `((params.resolution ?? "2k") == "8k" ? 0.3402 : (params.resolution ?? "2k") == "4k" ? 0.113 : (params.resolution ?? "2k") == "1k" ? 0.0336 : 0.0504)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-3/dense-perception", "image": "https://static.sandbase.ai/examples/9ac3aa1a-90d3-40a8-8b5f-ae6a9f058bf4/input/42fe769a-0b1f-4912-91fe-858f150dda66.jpg", "prompt": "metric_depth"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3/dense-perception', {'image': 'https://static.sandbase.ai/examples/9ac3aa1a-90d3-40a8-8b5f-ae6a9f058bf4/input/42fe769a-0b1f-4912-91fe-858f150dda66.jpg', 'prompt': 'metric_depth'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/nano-banana-3/dense-perception", {
  "image": "https://static.sandbase.ai/examples/9ac3aa1a-90d3-40a8-8b5f-ae6a9f058bf4/input/42fe769a-0b1f-4912-91fe-858f150dda66.jpg",
  "prompt": "metric_depth"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/nano-banana-3/dense-perception", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/9ac3aa1a-90d3-40a8-8b5f-ae6a9f058bf4/input/42fe769a-0b1f-4912-91fe-858f150dda66.jpg",
	"prompt": "metric_depth",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | URL of the input image.  |
| `prompt` | string | yes | Which map to produce. instance_segmentation: flat-color mask per object on black. metric_depth: rainbow gradient from near (red) to far (violet). surface_normals: camera-space RGB normal map. one of: `instance_segmentation`, `metric_depth`, `surface_normals` |
| `resolution` | string |  | Output resolution tier. Tiers are by pixel area; the output keeps the input aspect ratio. one of: `1k`, `2k`, `4k`, `8k`; default `"2k"` |

## Details

Turn an image into a pixel-aligned perception map with Nano Banana 3: per-object instance masks, a depth map, or a surface normal map.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Source image. |
| `prompt` | `instance_segmentation` / `metric_depth` / `surface_normals`, required | — | `instance_segmentation`: each object in its own flat color on black. `metric_depth`: rainbow gradient, red nearest to violet farthest. `surface_normals`: camera-space RGB normals. |
| `resolution` | `1k` / `2k` / `4k` / `8k` | `2k` | Output tier by pixel area. The output keeps the input aspect ratio. |
### Billing
| Resolution | Price |
|---|---|
| 1K | $0.0336 |
| 2K (default) | $0.0504 |
| 4K | $0.113 |
| 8K | $0.3402 |
Failed runs are not charged.
### Limits
- Maps are generated images, not measured values: depth is relative and colors are approximate. Use them for previews, compositing and creative work, not metrology.
### Also on SandBase
- `google/nano-banana-3/segment`, `google/nano-banana-3/upscale`, `google/nano-banana-3/edit`.

---
Machine-readable: [`catalog/models/google/nano-banana-3/dense-perception.json`](../../../../catalog/models/google/nano-banana-3/dense-perception.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3/dense-perception
