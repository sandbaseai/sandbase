# Midjourney V8.2 Retexture API: pricing, parameters and code examples

`midjourney/midjourney-v8.2/retexture` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.133 per run, depending on parameters · **Modes:** async

Midjourney V8.2 Retexture changes the materials, lighting and style of any image while keeping its structure.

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
  -d '{"model": "midjourney/midjourney-v8.2/retexture", "image": "https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png", "prompt": "Retexture the backpack as woven rattan with brass buckles, warm studio light"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.2/retexture', {'image': 'https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png', 'prompt': 'Retexture the backpack as woven rattan with brass buckles, warm studio light'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v8.2/retexture", {
  "image": "https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png",
  "prompt": "Retexture the backpack as woven rattan with brass buckles, warm studio light"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v8.2/retexture", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png",
	"prompt": "Retexture the backpack as woven rattan with brass buckles, warm studio light",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable.  |
| `prompt` | string | yes | New materials, lighting and style; the image structure is kept.  |

## Details

Midjourney V8.2 Retexture changes the materials, lighting and style of any image while keeping its structure.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable. |
| `prompt` | string, required | — | Up to 8,100 characters. New materials, lighting and style; the image structure is kept. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.133 |

Failed runs are not charged.

### Prompting

- The image URL must be public and load within about 10 seconds; images hosted outside fast CDNs often fail.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v8.2`: Midjourney V8.2
- `midjourney/midjourney-v8.2/variation`: Midjourney V8.2 Variation
- `midjourney/midjourney-v8.2/remix`: Midjourney V8.2 Remix
- `midjourney/midjourney-v8.2/edit`: Midjourney V8.2 Canvas Edit
- `midjourney/midjourney-v8.2/upload-paint`: Midjourney V8.2 Upload Paint
- `midjourney/midjourney-v8.2/remove-bg`: Midjourney V8.2 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.2/retexture.json`](../../../../catalog/models/midjourney/midjourney-v8.2/retexture.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.2/retexture
