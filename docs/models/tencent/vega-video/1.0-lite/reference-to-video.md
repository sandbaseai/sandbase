# Vega Video 1.0 Lite Reference to Video API: pricing, parameters and code examples

`tencent/vega-video/1.0-lite/reference-to-video` · video generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2885 per call · **Modes:** async

Vega Video 1.0 Lite by Tencent Cloud WAND creates a 480p to 4K video of 4 to 15 seconds guided by up to 9 reference images, 3 video clips and 3 audio clips.

## Pricing

- Depends on parameters (`params.duration`, `params.images`, `params.resolution`, `params.videos`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/vega-video/1.0-lite/reference-to-video", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/e5e64c53-aaf8-491d-8126-ad97c291c272.jpg", "https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/70f8c1a7-3ce1-4871-bde4-003f68be94a8.webp"], "prompt": "The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/vega-video/1.0-lite/reference-to-video', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/e5e64c53-aaf8-491d-8126-ad97c291c272.jpg', 'https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/70f8c1a7-3ce1-4871-bde4-003f68be94a8.webp'], 'prompt': 'The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/vega-video/1.0-lite/reference-to-video", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/e5e64c53-aaf8-491d-8126-ad97c291c272.jpg",
    "https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/70f8c1a7-3ce1-4871-bde4-003f68be94a8.webp"
  ],
  "prompt": "The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/vega-video/1.0-lite/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"images": []any{"https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/e5e64c53-aaf8-491d-8126-ad97c291c272.jpg", "https://static.sandbase.ai/examples/c0df0e2c-4d39-494b-ad8e-715d72a3c4a5/input/70f8c1a7-3ce1-4871-bde4-003f68be94a8.webp"},
	"prompt": "The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audios` | array |  | Up to 3 audio clips (files or URLs), each up to 15 MB. Use together with reference images or videos.  |
| `images` | array |  | Up to 9 images (files or URLs), each up to 30 MB, aspect ratio between 1:4 and 4:1.  |
| `prompt` | string | yes | Describe how to use the references, the scene and the motion.  |
| `videos` | array |  | Up to 3 videos (files or URLs), each up to 50 MB.  |
| `duration` | integer |  | Output video duration in seconds (4-15). Billed per second. default `5`; range 4–15 |
| `resolution` | string |  | Output resolution. Price per second depends on resolution. one of: `480p`, `768p`, `1080p`, `2k`, `4k`; default `"768p"` |
| `aspect_ratio` | string |  | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. one of: `adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"adaptive"` |

## Details

WAND Vega Video 1.0 by Tencent Cloud, the cost-efficient tier with output up to 4K. This endpoint creates a 480p–4K video of 4 to 15 seconds guided by up to 9 reference images, 3 video clips and 3 audio clips.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe how to use the references, the scene and the motion. |
| `images` | array | — | Up to 9 images (files or URLs), each up to 30 MB, aspect ratio between 1:4 and 4:1. |
| `videos` | array | — | Up to 3 videos (files or URLs), each up to 50 MB. |
| `audios` | array | — | Up to 3 audio clips (files or URLs), each up to 15 MB. Use together with reference images or videos. |
| `duration` | integer | 5 | Output video duration in seconds (4-15). Billed per second. |
| `aspect_ratio` | `adaptive` / `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | adaptive | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. |
| `resolution` | `480p` / `768p` / `1080p` / `2k` / `4k` | 768p | Output resolution. Price per second depends on resolution. |

### Billing

Billed per output second by resolution. The quote uses the requested `duration`.

| Resolution | Per second | 5s clip |
|---|---|---|
| 480p | $0.0457 | $0.2285 |
| 768p | $0.0577 | $0.2885 |
| 1080p | $0.0769 | $0.3845 |
| 2K | $0.0962 | $0.4810 |
| 4K | $0.1154 | $0.5770 |

Reference videos are billed per input second at the same per-second rate as the output resolution. The first 5 reference images are free; each additional image costs $0.03.

Failed runs are not charged.

### Limits

- Duration 4–15 seconds (integer).
- Input files: images ≤ 30 MB, videos ≤ 50 MB, audio ≤ 15 MB; URLs must be publicly downloadable.
- Reference audio must be combined with reference images or videos.
- Reference images must have an aspect ratio between 1:4 and 4:1.
- First/last frames cannot be mixed with references; use Image to Video for frames.

---
Machine-readable: [`catalog/models/tencent/vega-video/1.0-lite/reference-to-video.json`](../../../../../catalog/models/tencent/vega-video/1.0-lite/reference-to-video.json) · Store page: https://www.sandbase.ai/model/tencent/vega-video/1.0-lite/reference-to-video
