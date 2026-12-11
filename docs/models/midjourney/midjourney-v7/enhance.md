# Midjourney V7 Enhance API: pricing, parameters and code examples

`midjourney/midjourney-v7/enhance` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.089 per run, depending on parameters · **Modes:** async

Midjourney V7 Enhance re-renders a Midjourney V7 Draft result at full quality.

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
  -d '{"model": "midjourney/midjourney-v7/enhance", "image_number": 0, "prediction_id": "4f10663c-78ef-4f41-8dc6-cb099144790c"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7/enhance', {'image_number': 0, 'prediction_id': '4f10663c-78ef-4f41-8dc6-cb099144790c'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v7/enhance", {
  "image_number": 0,
  "prediction_id": "4f10663c-78ef-4f41-8dc6-cb099144790c"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v7/enhance", sandbase.Params{
	"image_number": 0,
	"prediction_id": "4f10663c-78ef-4f41-8dc6-cb099144790c",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image_number` | integer |  | Which image of the source prediction to use (0-3). default `0`; range 0–3 |
| `prediction_id` | string | yes | ID of a completed Midjourney V7 prediction run with speed `draft`, from your organization.  |

## Details

Midjourney V7 Enhance re-renders a Midjourney V7 Draft result at full quality.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prediction_id` | string, required | — | ID of a completed Midjourney V7 prediction run with speed `draft`, from your organization. |
| `image_number` | integer 0-3 | `0` | Which image of the source prediction to use (0-3). |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.089 |

Failed runs are not charged.

### Prompting

- `prediction_id` is the `id` of a completed prediction of: `midjourney/midjourney-v7`. It must belong to your organization.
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
Machine-readable: [`catalog/models/midjourney/midjourney-v7/enhance.json`](../../../../catalog/models/midjourney/midjourney-v7/enhance.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7/enhance
