# Meta Muse Image 2 Text to Image API: pricing, parameters and code examples

`meta/muse-image-2/text-to-image` · image generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.01 to $0.1 per run, depending on parameters · **Modes:** async

Generate images from text prompts with Meta Muse Image 2, Meta's latest image model with strong prompt following and legible in-image text.

## Pricing

- Depends on parameters (`params.num_images`).

| parameters | USD |
|---|---|
| num_images=1 | 0.01 |
| num_images=10 | 0.1 |

Formula: `(params.num_images ?? 1) * 0.01`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/muse-image-2/text-to-image", "aspect_ratio": "16:9", "prompt": "A cozy bookstore café on a rainy evening, warm lamplight spilling onto wet cobblestones, a hand-painted sign reading \"Muse Books\" above the door"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/muse-image-2/text-to-image', {'aspect_ratio': '16:9', 'prompt': 'A cozy bookstore café on a rainy evening, warm lamplight spilling onto wet cobblestones, a hand-painted sign reading "Muse Books" above the door'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/muse-image-2/text-to-image", {
  "aspect_ratio": "16:9",
  "prompt": "A cozy bookstore café on a rainy evening, warm lamplight spilling onto wet cobblestones, a hand-painted sign reading \"Muse Books\" above the door"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/muse-image-2/text-to-image", sandbase.Params{
	"aspect_ratio": "16:9",
	"prompt": "A cozy bookstore café on a rainy evening, warm lamplight spilling onto wet cobblestones, a hand-painted sign reading \"Muse Books\" above the door",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Text prompt describing the image to generate.  |
| `num_images` | integer |  | Number of images to generate (1-10). Billed per image. default `1`; range 1–10 |
| `aspect_ratio` | string |  | Aspect ratio of the output image. Omit to let the model choose (edit follows the first input image). one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | File format of the output image. one of: `webp`, `jpeg`, `png`; default `"webp"` |

## Details

Meta Muse Image 2 generates images from a text prompt, with strong prompt following and readable in-image text.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the subject, style, lighting, and any text to render. |
| `aspect_ratio` | `21:9` … `9:16` (10 options) | — | Omit to let the model choose. |
| `num_images` | integer 1–10 | 1 | Billed per image. |
| `output_format` | `webp` / `jpeg` / `png` | `webp` | Output file format. |
### Billing
$0.01 per generated image.
| Request | Price |
|---|---:|
| 1 image (default) | $0.01 |
| 4 images | $0.04 |
| 10 images | $0.10 |
Failed runs are not charged.
### Also on SandBase
`meta/muse-image-2/edit` for editing and combining images.

---
Machine-readable: [`catalog/models/meta/muse-image-2/text-to-image.json`](../../../../catalog/models/meta/muse-image-2/text-to-image.json) · Store page: https://www.sandbase.ai/model/meta/muse-image-2/text-to-image
