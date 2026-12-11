# Midjourney V7 API: pricing, parameters and code examples

`midjourney/midjourney-v7` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.044 to $0.177 per run, depending on parameters · **Modes:** async

Midjourney V7 text-to-image and image-prompt generation with native Midjourney prompt parameters.

## Pricing

- Depends on parameters (`params.speed`).

| parameters | USD |
|---|---|
| speed="draft" | 0.044 |
| speed="fast" | 0.089 |
| speed="turbo" | 0.177 |

Formula: `(params.speed ?? "fast") == "draft" ? 0.044 : ((params.speed ?? "fast") == "turbo" ? 0.177 : 0.089)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v7", "prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9", "speed": "turbo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7', {'prompt': 'Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9', 'speed': 'turbo'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v7", {
  "prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9",
  "speed": "turbo"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v7", sandbase.Params{
	"prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9",
	"speed": "turbo",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `speed` | string |  | draft is cheapest, turbo is the fastest and costs about 2x fast. one of: `draft`, `fast`, `turbo`; default `"fast"` |
| `prompt` | string | yes | Text prompt with native Midjourney parameters such as --ar 16:9 --s 500. Put image URLs at the start for image prompts.  |

## Details

Midjourney V7 text-to-image and image-prompt generation with native Midjourney prompt parameters.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,192 characters. Text prompt with native Midjourney parameters such as --ar 16:9 --s 500. Put image URLs at the start for image prompts. |
| `speed` | `draft` / `fast` / `turbo` | `fast` | draft is cheapest, turbo is the fastest and costs about 2x fast. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Draft | $0.044 |
| Fast | $0.089 |
| Turbo | $0.177 |

Failed runs are not charged.

### Prompting

- Write native Midjourney syntax in the prompt: `--ar 16:9`, `--s 500`, `--chaos 15`, `--sref <url>`, `--seed`.
- Image prompts: put public image URLs at the start of the prompt. One image needs text after it.
- Speed and quality are request fields; `--v`, `--niji`, `--fast`, `--hd` in the prompt are ignored.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v7/variation`: Midjourney V7 Variation
- `midjourney/midjourney-v7/remix`: Midjourney V7 Remix
- `midjourney/midjourney-v7/edit`: Midjourney V7 Canvas Edit
- `midjourney/midjourney-v7/retexture`: Midjourney V7 Retexture
- `midjourney/midjourney-v7/upload-paint`: Midjourney V7 Upload Paint
- `midjourney/midjourney-v7/remove-bg`: Midjourney V7 Remove Background
- `midjourney/midjourney-v7/upscale`: Midjourney V7 Upscale
- `midjourney/midjourney-v7/enhance`: Midjourney V7 Enhance

---
Machine-readable: [`catalog/models/midjourney/midjourney-v7.json`](../../../catalog/models/midjourney/midjourney-v7.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7
