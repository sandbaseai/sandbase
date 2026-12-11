# Midjourney V8.2 Variation API: pricing, parameters and code examples

`midjourney/midjourney-v8.2/variation` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.133 per run, depending on parameters · **Modes:** async

Midjourney V8.2 Variation creates subtle or strong variations of one image from an earlier Midjourney V8.2 prediction.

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
  -d '{"model": "midjourney/midjourney-v8.2/variation", "image_number": 1, "prediction_id": "cd28fabd-92a3-4d57-b9af-2d818507c7f8", "type": "subtle"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.2/variation', {'image_number': 1, 'prediction_id': 'cd28fabd-92a3-4d57-b9af-2d818507c7f8', 'type': 'subtle'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v8.2/variation", {
  "image_number": 1,
  "prediction_id": "cd28fabd-92a3-4d57-b9af-2d818507c7f8",
  "type": "subtle"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v8.2/variation", sandbase.Params{
	"image_number": 1,
	"prediction_id": "cd28fabd-92a3-4d57-b9af-2d818507c7f8",
	"type": "subtle",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | subtle keeps the composition close; strong explores further. one of: `subtle`, `strong`; default `"subtle"` |
| `image_number` | integer |  | Which image of the source prediction to use: 0-3 for a Fast result, 0-23 for a Draft result. default `0`; range 0–23 |
| `prediction_id` | string | yes | ID of a completed Midjourney V8.2 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source.  |

## Details

Midjourney V8.2 Variation creates subtle or strong variations of one image from an earlier Midjourney V8.2 prediction.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prediction_id` | string, required | — | ID of a completed Midjourney V8.2 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source. |
| `image_number` | integer 0-23 | `0` | Which image of the source prediction to use: 0-3 for a Fast result, 0-23 for a Draft result. |
| `type` | `subtle` / `strong` | `subtle` | subtle keeps the composition close; strong explores further. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.133 |

Failed runs are not charged.

### Prompting

- `prediction_id` is the `id` of a completed prediction of: `midjourney/midjourney-v8.2`, `midjourney/midjourney-v8.2/variation`, `midjourney/midjourney-v8.2/remix`, `midjourney/midjourney-v8.2/edit`. It must belong to your organization.
- `image_number` picks one image of that result: 0-3 for a Fast result, 0-23 for a Draft result.
- Upstream renders V8.2 variation, remix and canvas edit with the V7 engine, so the style can differ slightly.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v8.2`: Midjourney V8.2
- `midjourney/midjourney-v8.2/remix`: Midjourney V8.2 Remix
- `midjourney/midjourney-v8.2/edit`: Midjourney V8.2 Canvas Edit
- `midjourney/midjourney-v8.2/retexture`: Midjourney V8.2 Retexture
- `midjourney/midjourney-v8.2/upload-paint`: Midjourney V8.2 Upload Paint
- `midjourney/midjourney-v8.2/remove-bg`: Midjourney V8.2 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.2/variation.json`](../../../../catalog/models/midjourney/midjourney-v8.2/variation.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.2/variation
