# Grok Imagine Image Quality Text to Image API: pricing, parameters and code examples

`x-ai/grok-imagine-image/quality` · image generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.051 per call · **Modes:** async

Grok Imagine Image Quality by xAI - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and high-resolution output for creative and commercial use.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.051**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-image/quality", "aspect_ratio": "3:2", "prompt": "Ultra-detailed macro photo of an orb spider web covered in morning dew drops in an English meadow, each drop reflecting the sunrise, blurred wildflowers behind", "resolution": "2k"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-image/quality', {'aspect_ratio': '3:2', 'prompt': 'Ultra-detailed macro photo of an orb spider web covered in morning dew drops in an English meadow, each drop reflecting the sunrise, blurred wildflowers behind', 'resolution': '2k'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-image/quality", {
  "aspect_ratio": "3:2",
  "prompt": "Ultra-detailed macro photo of an orb spider web covered in morning dew drops in an English meadow, each drop reflecting the sunrise, blurred wildflowers behind",
  "resolution": "2k"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-image/quality", sandbase.Params{
	"aspect_ratio": "3:2",
	"prompt": "Ultra-detailed macro photo of an orb spider web covered in morning dew drops in an English meadow, each drop reflecting the sunrise, blurred wildflowers behind",
	"resolution": "2k",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Text description of the desired image.  |
| `resolution` | string |  | Resolution of the generated image. `1k` for standard resolution, `2k` for high resolution. one of: `1k`, `2k`; default `"1k"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |

## Details

Grok Imagine Image Quality now runs on [Grok Imagine Image 2.0](/models/x-ai/grok-imagine-image-2.0), xAI's current image model, at medium quality. The earlier Quality model was a preview that xAI replaced with Image 2.0. Requests keep the same fields; there is nothing to change in your code.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. `5:4` and `4:5` are sent as `4:3` and `3:4`, the closest shapes Image 2.0 supports. |
| `resolution` | `1k` / `2k` | `1k` | Sets the per-image rate. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). xAI's price for Image 2.0 at medium quality: $0.06 per image at 1K and $0.08 at 2K.

| Request | 1k | 2k |
|---|---|---|
| One image | $0.06 | $0.08 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear.

### Limits

- One output image per request.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Image 2.0](/models/x-ai/grok-imagine-image-2.0) takes generation and editing in one model, with every quality level and 1.5K, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-image-2.0`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-image/quality.json`](../../../../catalog/models/x-ai/grok-imagine-image/quality.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-image/quality
