# Grok Imagine Video 1.5 Reference to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/1.5/reference-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.08 to $2.1 per run, depending on parameters · **Modes:** async

Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and professional-grade video output.

## Pricing

- Depends on parameters (`params.duration`, `params.images`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, resolution="480p" | 0.08 |
| duration=1, resolution="720p" | 0.14 |
| duration=8, resolution="480p" | 0.64 |
| duration=8, resolution="720p" | 1.12 |
| duration=15, resolution="480p" | 1.2 |
| duration=15, resolution="720p" | 2.1 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "720p" ? 0.14 : 0.08) + len(params.images ?? []) * 0.01`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/1.5/reference-to-video", "prompt": "The person from <IMAGE_0> walks through a rainy neon-lit street.", "images": ["<images>"]}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/1.5/reference-to-video', {'prompt': 'The person from <IMAGE_0> walks through a rainy neon-lit street.', 'images': ['<images>']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/1.5/reference-to-video", {
  "prompt": "The person from <IMAGE_0> walks through a rainy neon-lit street.",
  "images": [
    "<images>"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/1.5/reference-to-video", sandbase.Params{
	"prompt": "The person from <IMAGE_0> walks through a rainy neon-lit street.",
	"images": []any{"<images>"},
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `images` | array | yes | One or more reference image URLs to guide the video generation as style and content references. Reference in prompt as <IMAGE_0>, <IMAGE_1>, etc. Maximum 7 images.  |
| `prompt` | string | yes | Text prompt describing the video. Tag references as <IMAGE_0>, <IMAGE_1>, etc.  |
| `duration` | integer |  | Video duration in seconds. default `8`; range 1–15 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |

## Details

Grok Imagine Video 1.5 reference-to-video: reference images keep characters and objects consistent in a 1–15 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output frame shape. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 8 | Output length in seconds. |
| `images` | image URL[], required | — | Reference images, Image 1, Image 2, … |

### Billing

Per output second: $0.08 at 480p and $0.14 at 720p, plus $0.01 per reference image.

| Output | 480p | 720p |
|---|---|---|
| 8s (default) | $0.65 | $1.13 |
| 15s | $1.21 | $2.11 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### Also on SandBase

Other Grok Imagine Video 1.5 endpoints: `xai/grok-imagine-video/1.5/text-to-video`, `xai/grok-imagine-video/1.5/image-to-video`, `xai/grok-imagine-video/1.5/lite/text-to-video`, `xai/grok-imagine-video/1.5/lite/image-to-video`, `xai/grok-imagine-video/text-to-video` (previous version).

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/1.5/reference-to-video.json`](../../../../../catalog/models/x-ai/grok-imagine-video/1.5/reference-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/1.5/reference-to-video
