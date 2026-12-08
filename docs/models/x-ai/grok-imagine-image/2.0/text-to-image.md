# Grok Imagine Image 2.0 Text to Image API: pricing, parameters and code examples

`x-ai/grok-imagine-image/2.0/text-to-image` · image generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.051 per call · **Modes:** async

Grok Imagine Image 2.0 by xAI - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and high-resolution output for creative and commercial use.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.051**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-image/2.0/text-to-image", "aspect_ratio": "1:1", "prompt": "A layered papercut illustration of a coral reef seen from above, sea turtles and clownfish between the coral, many layers of coloured paper casting soft shadows, turquoise and coral palette", "resolution": "1k"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-image/2.0/text-to-image', {'aspect_ratio': '1:1', 'prompt': 'A layered papercut illustration of a coral reef seen from above, sea turtles and clownfish between the coral, many layers of coloured paper casting soft shadows, turquoise and coral palette', 'resolution': '1k'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-image/2.0/text-to-image", {
  "aspect_ratio": "1:1",
  "prompt": "A layered papercut illustration of a coral reef seen from above, sea turtles and clownfish between the coral, many layers of coloured paper casting soft shadows, turquoise and coral palette",
  "resolution": "1k"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-image/2.0/text-to-image", sandbase.Params{
	"aspect_ratio": "1:1",
	"prompt": "A layered papercut illustration of a coral reef seen from above, sea turtles and clownfish between the coral, many layers of coloured paper casting soft shadows, turquoise and coral palette",
	"resolution": "1k",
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
| `quality` | string |  | Quality level of the generated image. one of: `low`, `medium`; default `"medium"` |
| `resolution` | string |  | Resolution of the generated image. `1k` for standard resolution, `2k` for high resolution. one of: `1k`, `2k`; default `"1k"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"jpeg"` |

## Details

Grok Imagine Image 2.0 generates images at two quality levels and 1K or 2K.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |
| `resolution` | `1k` / `2k` | `1k` | Sets the per-image rate. |
| `output_format` | `jpeg` / `png` | `jpeg` | Output file format. |
| `quality` | `low` / `medium` | `medium` | Sets the per-image rate. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). Per image: $0.04 (low) or $0.06 (medium) at 1K; $0.06 or $0.08 at 2K.

| Request | 1k | 2k |
|---|---|---|
| low | $0.04 | $0.06 |
| medium | $0.06 | $0.08 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear.

### Limits

- One output image per request.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Image 2.0](/models/x-ai/grok-imagine-image-2.0) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-image-2.0`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-image/2.0/text-to-image.json`](../../../../../catalog/models/x-ai/grok-imagine-image/2.0/text-to-image.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-image/2.0/text-to-image
