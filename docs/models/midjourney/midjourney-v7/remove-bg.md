# Midjourney V7 Remove Background API: pricing, parameters and code examples

`midjourney/midjourney-v7/remove-bg` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.089 per run, depending on parameters · **Modes:** async

Midjourney V7 Remove Background cuts out the subject of an image and returns a transparent PNG.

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
  -d '{"model": "midjourney/midjourney-v7/remove-bg", "image": "https://static.sandbase.ai/examples/4328d059-ec70-4794-a35d-2dd1015023e9/input/94e0f557-56d4-45d0-a7f6-116b937160de.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7/remove-bg', {'image': 'https://static.sandbase.ai/examples/4328d059-ec70-4794-a35d-2dd1015023e9/input/94e0f557-56d4-45d0-a7f6-116b937160de.png'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v7/remove-bg", {
  "image": "https://static.sandbase.ai/examples/4328d059-ec70-4794-a35d-2dd1015023e9/input/94e0f557-56d4-45d0-a7f6-116b937160de.png"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v7/remove-bg", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/4328d059-ec70-4794-a35d-2dd1015023e9/input/94e0f557-56d4-45d0-a7f6-116b937160de.png",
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

## Details

Midjourney V7 Remove Background cuts out the subject of an image and returns a transparent PNG.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.089 |

Failed runs are not charged.

### Prompting

- The image URL must be public and load within about 10 seconds; images hosted outside fast CDNs often fail.

### Limits

- Output: 1 transparent PNG per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v7`: Midjourney V7
- `midjourney/midjourney-v7/variation`: Midjourney V7 Variation
- `midjourney/midjourney-v7/remix`: Midjourney V7 Remix
- `midjourney/midjourney-v7/edit`: Midjourney V7 Canvas Edit
- `midjourney/midjourney-v7/retexture`: Midjourney V7 Retexture
- `midjourney/midjourney-v7/upload-paint`: Midjourney V7 Upload Paint
- `midjourney/midjourney-v7/upscale`: Midjourney V7 Upscale
- `midjourney/midjourney-v7/enhance`: Midjourney V7 Enhance

---
Machine-readable: [`catalog/models/midjourney/midjourney-v7/remove-bg.json`](../../../../catalog/models/midjourney/midjourney-v7/remove-bg.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7/remove-bg
