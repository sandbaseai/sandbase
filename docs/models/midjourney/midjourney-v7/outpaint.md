# Midjourney V7 Outpaint API: pricing, parameters and code examples

`midjourney/midjourney-v7/outpaint` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.089 per run, depending on parameters · **Modes:** async

Midjourney V7 Outpaint zooms out from one image of an earlier Midjourney V7 prediction and fills in the surroundings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.089 |

Formula: `0.089`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v7/outpaint", "prediction_id": "aea69d7d-1cec-4fb6-82bb-64219478db9e", "prompt": "a wide golden meadow at sunset", "scale": 2}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7/outpaint', {'prediction_id': 'aea69d7d-1cec-4fb6-82bb-64219478db9e', 'prompt': 'a wide golden meadow at sunset', 'scale': 2})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v7/outpaint", {
  "prediction_id": "aea69d7d-1cec-4fb6-82bb-64219478db9e",
  "prompt": "a wide golden meadow at sunset",
  "scale": 2
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v7/outpaint", sandbase.Params{
	"prediction_id": "aea69d7d-1cec-4fb6-82bb-64219478db9e",
	"prompt": "a wide golden meadow at sunset",
	"scale": 2,
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `scale` | number |  | Zoom-out ratio; the image is extended evenly on all sides. default `1.5`; range 1.1–2 |
| `prompt` | string |  | Optional prompt for the new surroundings.  |
| `image_number` | integer |  | Which image of the source prediction to use (0-3). default `0`; range 0–3 |
| `prediction_id` | string | yes | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source.  |

## Details

Midjourney V7 Outpaint zooms out from one image of an earlier Midjourney V7 prediction and fills in the surroundings.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Up to 8,192 characters. Optional prompt for the new surroundings. |
| `prediction_id` | string, required | — | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source. |
| `image_number` | integer 0-3 | `0` | Which image of the source prediction to use (0-3). |
| `scale` | number 1.1-2.0 | `1.5` | Zoom-out ratio; the image is extended evenly on all sides. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.089 |

Failed runs are not charged.

### Prompting

- `prediction_id` is the `id` of a completed prediction of: `midjourney/midjourney-v7`, `midjourney/midjourney-v7/variation`, `midjourney/midjourney-v7/remix`, `midjourney/midjourney-v7/edit`, `midjourney/midjourney-v7/pan`, `midjourney/midjourney-v7/outpaint`. It must belong to your organization.
- `image_number` picks one of the 4 images of that result (0-3).

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v7`: Midjourney V7
- `midjourney/midjourney-v7/variation`: Midjourney V7 Variation
- `midjourney/midjourney-v7/remix`: Midjourney V7 Remix
- `midjourney/midjourney-v7/edit`: Midjourney V7 Canvas Edit
- `midjourney/midjourney-v7/retexture`: Midjourney V7 Retexture
- `midjourney/midjourney-v7/upload-paint`: Midjourney V7 Upload Paint
- `midjourney/midjourney-v7/remove-bg`: Midjourney V7 Remove Background
- `midjourney/midjourney-v7/upscale`: Midjourney V7 Upscale

---
Machine-readable: [`catalog/models/midjourney/midjourney-v7/outpaint.json`](../../../../catalog/models/midjourney/midjourney-v7/outpaint.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7/outpaint
