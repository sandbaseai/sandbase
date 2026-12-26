# Kling 4.5 Preview Reference to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v4.5-preview/reference-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.147 to $8.865 per run, depending on parameters · **Modes:** async

Kling 4.5 Preview Reference to Video by Kuaishou generates a 3-45 second video at 480p or 1080p that keeps characters, props, products and settings from 1 to 9 reference images. It is an early-access preview of Kling 4.5 with stronger motion, camera control and prompt adherence than Kling 4.0.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="480p" | 0.147 |
| duration=3, resolution="1080p" | 0.591 |
| duration=10, resolution="480p" | 0.49 |
| duration=10, resolution="1080p" | 1.97 |
| duration=45, resolution="480p" | 2.205 |
| duration=45, resolution="1080p" | 8.865 |

Formula: `(params.duration ?? 10) * ((params.resolution ?? "1080p") == "480p" ? 0.049 : 0.197)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v4.5-preview/reference-to-video", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/8873cb61-1d0a-4e64-9078-4c2681f5a815.png", "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/efd0e2e7-bc63-4b97-a0e3-ddc89ab0460f.png", "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/13859e44-5109-48ef-b257-66ca4301c65c.png", "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/71f55ae3-df9a-43b0-bc35-29061a7a3757.png"], "prompt": "A photorealistic live-action cinematic sequence on the streets of a coastal city at dusk, natural handheld camera. @Image1 is the lead actor in a dark charcoal tactical outfit. @Image2 is the motorcycle camera operator in dark workwear and a helmet. @Image3 is the dark blue sportbike he rides. @Image4 is the red sports car driven by the lead actor; all three views show the same car. 0-4s: the lead actor drives the red sports car fast through traffic, quick cuts between the spinning rear wheel, his eyes and the steering wheel. 4-10s: the camera pulls out through the open driver-side window to reveal the camera operator standing on the foot pegs of the blue sportbike beside the car, aiming a shoulder-mounted camera at the driver. Keep identities, vehicles and costumes consistent."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v4.5-preview/reference-to-video', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/8873cb61-1d0a-4e64-9078-4c2681f5a815.png', 'https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/efd0e2e7-bc63-4b97-a0e3-ddc89ab0460f.png', 'https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/13859e44-5109-48ef-b257-66ca4301c65c.png', 'https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/71f55ae3-df9a-43b0-bc35-29061a7a3757.png'], 'prompt': 'A photorealistic live-action cinematic sequence on the streets of a coastal city at dusk, natural handheld camera. @Image1 is the lead actor in a dark charcoal tactical outfit. @Image2 is the motorcycle camera operator in dark workwear and a helmet. @Image3 is the dark blue sportbike he rides. @Image4 is the red sports car driven by the lead actor; all three views show the same car. 0-4s: the lead actor drives the red sports car fast through traffic, quick cuts between the spinning rear wheel, his eyes and the steering wheel. 4-10s: the camera pulls out through the open driver-side window to reveal the camera operator standing on the foot pegs of the blue sportbike beside the car, aiming a shoulder-mounted camera at the driver. Keep identities, vehicles and costumes consistent.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kwaivgi/kling-video/v4.5-preview/reference-to-video", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/8873cb61-1d0a-4e64-9078-4c2681f5a815.png",
    "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/efd0e2e7-bc63-4b97-a0e3-ddc89ab0460f.png",
    "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/13859e44-5109-48ef-b257-66ca4301c65c.png",
    "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/71f55ae3-df9a-43b0-bc35-29061a7a3757.png"
  ],
  "prompt": "A photorealistic live-action cinematic sequence on the streets of a coastal city at dusk, natural handheld camera. @Image1 is the lead actor in a dark charcoal tactical outfit. @Image2 is the motorcycle camera operator in dark workwear and a helmet. @Image3 is the dark blue sportbike he rides. @Image4 is the red sports car driven by the lead actor; all three views show the same car. 0-4s: the lead actor drives the red sports car fast through traffic, quick cuts between the spinning rear wheel, his eyes and the steering wheel. 4-10s: the camera pulls out through the open driver-side window to reveal the camera operator standing on the foot pegs of the blue sportbike beside the car, aiming a shoulder-mounted camera at the driver. Keep identities, vehicles and costumes consistent."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kwaivgi/kling-video/v4.5-preview/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"images": []any{"https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/8873cb61-1d0a-4e64-9078-4c2681f5a815.png", "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/efd0e2e7-bc63-4b97-a0e3-ddc89ab0460f.png", "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/13859e44-5109-48ef-b257-66ca4301c65c.png", "https://static.sandbase.ai/examples/aa45dce1-71d2-4966-866b-e2e086abe5e1/input/71f55ae3-df9a-43b0-bc35-29061a7a3757.png"},
	"prompt": "A photorealistic live-action cinematic sequence on the streets of a coastal city at dusk, natural handheld camera. @Image1 is the lead actor in a dark charcoal tactical outfit. @Image2 is the motorcycle camera operator in dark workwear and a helmet. @Image3 is the dark blue sportbike he rides. @Image4 is the red sports car driven by the lead actor; all three views show the same car. 0-4s: the lead actor drives the red sports car fast through traffic, quick cuts between the spinning rear wheel, his eyes and the steering wheel. 4-10s: the camera pulls out through the open driver-side window to reveal the camera operator standing on the foot pegs of the blue sportbike beside the car, aiming a shoulder-mounted camera at the driver. Keep identities, vehicles and costumes consistent.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `images` | array | yes | 1 to 9 reference images (characters, props, products, settings), as image files or URLs, referenced in the prompt as @Image1, @Image2, ... JPG or PNG, min 300x300 px, aspect ratio 0.4-2.5, up to 30 MB each.  |
| `prompt` | string | yes | Text prompt describing the scene, action, camera and the role of each reference image. Refer to images as @Image1, @Image2, ...  |
| `duration` | integer |  | Output length in seconds (3-45). default `10`; range 3–45 |
| `resolution` | string |  | Output resolution. 480p is the lower-cost draft tier; a 480p result can be finished at 1080p with kwaivgi/kling-video/v4.5-preview/draft-to-video. one of: `480p`, `1080p`; default `"1080p"` |
| `aspect_ratio` | string |  | Output frame shape. Leave empty to use the ratio named in the prompt, or 16:9 if the prompt names none. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |

## Details

Kling 4.5 Preview reference-to-video turns 1 to 9 reference images (characters, props, products, settings) into a new 3–45 second clip at 480p or 1080p that keeps them consistent.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the scene and the role of each image. Refer to images as `@Image1`, `@Image2`, … |
| `images` | image file or URL[], required | — | 1 to 9 reference images. JPG or PNG, min 300×300 px, aspect ratio 2:5 to 5:2, up to 30 MB each. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | — | Leave empty to use the ratio named in the prompt, or 16:9 if none. |
| `resolution` | `480p` / `1080p` | `1080p` | Output resolution. 480p is the lower-cost draft tier: pass the result's `outputs[0].draft_id` to `kwaivgi/kling-video/v4.5-preview/draft-to-video` within 14 days to get the 1080p version. |
| `duration` | 3–45 | 10 | Output length in seconds. |
### Billing
Billed per output second: $0.049 at 480p (draft tier), $0.197 at 1080p.
| Output | Price |
|---|---|
| 10s, 1080p (default) | $1.97 |
| 10s, 480p | $0.49 |
| 5s, 1080p | $0.985 |
| 45s, 1080p | $8.865 |
Failed runs are not charged.
### Prompting
- Name every image in the prompt and say what it is, e.g. "@Image1 is the lead actor. @Image2 is the red sports car he drives."
- Describe shots and actions in order; time ranges such as "0-3s: …" help with longer clips.
### Limits
- Kling 4.5 is in early access (preview). Output and availability may change when the final release ships.
- Reference images only: no reference videos, voices, or start/end frames. For a start frame use `kwaivgi/kling-video/v4.5-preview/image-to-video`.
- The first moments of a clip may briefly show the reference images as a grid.
- Resolution is 480p or 1080p (no 720p or 4K).
### Also on SandBase
Kling 4.5 Preview: `kwaivgi/kling-video/v4.5-preview/text-to-video`, `kwaivgi/kling-video/v4.5-preview/image-to-video`, `kwaivgi/kling-video/v4.5-preview/draft-to-video`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v4.5-preview/reference-to-video.json`](../../../../../catalog/models/kwaivgi/kling-video/v4.5-preview/reference-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v4.5-preview/reference-to-video
