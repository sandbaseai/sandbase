# Midjourney V7 Pan API: pricing, parameters and code examples

`midjourney/midjourney-v7/pan` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.089 per run, depending on parameters · **Modes:** async

Midjourney V7 Pan extends one image from an earlier Midjourney V7 prediction in a chosen direction.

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
  -d '{"model": "midjourney/midjourney-v7/pan", "direction": "right", "prediction_id": "6e193d90-61d5-49a0-b3b2-6c12d8573541", "prompt": "the cove continues with a small sandy beach", "scale": 1.8}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7/pan', {'direction': 'right', 'prediction_id': '6e193d90-61d5-49a0-b3b2-6c12d8573541', 'prompt': 'the cove continues with a small sandy beach', 'scale': 1.8})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v7/pan", {
  "direction": "right",
  "prediction_id": "6e193d90-61d5-49a0-b3b2-6c12d8573541",
  "prompt": "the cove continues with a small sandy beach",
  "scale": 1.8
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v7/pan", sandbase.Params{
	"direction": "right",
	"prediction_id": "6e193d90-61d5-49a0-b3b2-6c12d8573541",
	"prompt": "the cove continues with a small sandy beach",
	"scale": 1.8,
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `scale` | number |  | Extension ratio along the chosen direction. default `1.5`; range 1.1–3 |
| `prompt` | string |  | Optional prompt for the extended area.  |
| `direction` | string |  | Side to extend. one of: `down`, `right`, `up`, `left`; default `"down"` |
| `image_number` | integer |  | Which image of the source prediction to use (0-3). default `0`; range 0–3 |
| `prediction_id` | string | yes | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source.  |

## Details

Midjourney V7 Pan extends one image from an earlier Midjourney V7 prediction in a chosen direction.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Up to 8,192 characters. Optional prompt for the extended area. |
| `prediction_id` | string, required | — | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source. |
| `image_number` | integer 0-3 | `0` | Which image of the source prediction to use (0-3). |
| `direction` | `down` / `right` / `up` / `left` | `down` | Side to extend. |
| `scale` | number 1.1-3.0 | `1.5` | Extension ratio along the chosen direction. |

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
Machine-readable: [`catalog/models/midjourney/midjourney-v7/pan.json`](../../../../catalog/models/midjourney/midjourney-v7/pan.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7/pan
