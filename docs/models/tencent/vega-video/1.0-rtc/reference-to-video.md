# Vega Video 1.0 RTC Reference to Video API: pricing, parameters and code examples

`tencent/vega-video/1.0-rtc/reference-to-video` · video generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.12 to $1.2 per run, depending on parameters · **Modes:** async

Vega Video 1.0 RTC by Tencent Cloud WAND creates a 480p to 1080p video of 4 to 15 seconds guided by up to 9 reference images, 3 video clips and 3 audio clips.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, resolution="480p" | 0.12 |
| duration=4, resolution="720p" | 0.2 |
| duration=4, resolution="1080p" | 0.32 |
| duration=5, resolution="480p" | 0.15 |
| duration=5, resolution="720p" | 0.25 |
| duration=5, resolution="1080p" | 0.4 |
| duration=15, resolution="480p" | 0.45 |
| duration=15, resolution="720p" | 0.75 |
| duration=15, resolution="1080p" | 1.2 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "720p") == "480p" ? 0.030 : ((params.resolution ?? "720p") == "1080p" ? 0.080 : 0.050))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/vega-video/1.0-rtc/reference-to-video", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/1004a76d-06e8-49d0-b2e1-17d8bee0e63b.jpg", "https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/6d66a849-93ed-4d74-9920-07298ba11075.webp"], "prompt": "The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/vega-video/1.0-rtc/reference-to-video', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/1004a76d-06e8-49d0-b2e1-17d8bee0e63b.jpg', 'https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/6d66a849-93ed-4d74-9920-07298ba11075.webp'], 'prompt': 'The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/vega-video/1.0-rtc/reference-to-video", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/1004a76d-06e8-49d0-b2e1-17d8bee0e63b.jpg",
    "https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/6d66a849-93ed-4d74-9920-07298ba11075.webp"
  ],
  "prompt": "The pink-haired basketball player in the blue jersey from image 2 walks into the jazz bar from image 1 and dances in front of the band while the camera tracks alongside."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/vega-video/1.0-rtc/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"images": []any{"https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/1004a76d-06e8-49d0-b2e1-17d8bee0e63b.jpg", "https://static.sandbase.ai/examples/966ccc27-7486-496b-9357-73e7537ca214/input/6d66a849-93ed-4d74-9920-07298ba11075.webp"},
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
| `resolution` | string |  | Output resolution. Price per second depends on resolution. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. one of: `adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"adaptive"` |

## Details

WAND Vega Video 1.0 by Tencent Cloud, a real-time tier that typically returns a 15-second clip in about 15 seconds. This endpoint creates a 480p–1080p video of 4 to 15 seconds guided by up to 9 reference images, 3 video clips and 3 audio clips.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe how to use the references, the scene and the motion. |
| `images` | array | — | Up to 9 images (files or URLs), each up to 30 MB, aspect ratio between 1:4 and 4:1. |
| `videos` | array | — | Up to 3 videos (files or URLs), each up to 50 MB. |
| `audios` | array | — | Up to 3 audio clips (files or URLs), each up to 15 MB. Use together with reference images or videos. |
| `duration` | integer | 5 | Output video duration in seconds (4-15). Billed per second. |
| `aspect_ratio` | `adaptive` / `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | adaptive | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. |
| `resolution` | `480p` / `720p` / `1080p` | 720p | Output resolution. Price per second depends on resolution. |

### Billing

Billed per output second by resolution. The quote uses the requested `duration`.

| Resolution | Per second | 5s clip |
|---|---|---|
| 480p | $0.030 | $0.150 |
| 720p | $0.050 | $0.250 |
| 1080p | $0.080 | $0.400 |

Failed runs are not charged.

### Limits

- Duration 4–15 seconds (integer).
- Input files: images ≤ 30 MB, videos ≤ 50 MB, audio ≤ 15 MB; URLs must be publicly downloadable.
- Reference audio must be combined with reference images or videos.
- Reference images must have an aspect ratio between 1:4 and 4:1.
- First/last frames cannot be mixed with references; use Image to Video for frames.

---
Machine-readable: [`catalog/models/tencent/vega-video/1.0-rtc/reference-to-video.json`](../../../../../catalog/models/tencent/vega-video/1.0-rtc/reference-to-video.json) · Store page: https://www.sandbase.ai/model/tencent/vega-video/1.0-rtc/reference-to-video
