# Vega Video 1.0 RTC Image to Video API: pricing, parameters and code examples

`tencent/vega-video/1.0-rtc/image-to-video` · video generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.12 to $1.2 per run, depending on parameters · **Modes:** async

Vega Video 1.0 RTC by Tencent Cloud WAND animates a first frame, or a first and last frame, into a 480p to 1080p video of 4 to 15 seconds.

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
  -d '{"model": "tencent/vega-video/1.0-rtc/image-to-video", "aspect_ratio": "16:9", "image": "https://static.sandbase.ai/examples/998d519a-9998-4be7-a26d-04b976210750/input/9705d4ec-4834-4005-9fa2-6736634c038c.webp", "prompt": "The player jumps and shoots; the ball drops through the hoop and the friends on the court cheer. Handheld camera follows the shot."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/vega-video/1.0-rtc/image-to-video', {'aspect_ratio': '16:9', 'image': 'https://static.sandbase.ai/examples/998d519a-9998-4be7-a26d-04b976210750/input/9705d4ec-4834-4005-9fa2-6736634c038c.webp', 'prompt': 'The player jumps and shoots; the ball drops through the hoop and the friends on the court cheer. Handheld camera follows the shot.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/vega-video/1.0-rtc/image-to-video", {
  "aspect_ratio": "16:9",
  "image": "https://static.sandbase.ai/examples/998d519a-9998-4be7-a26d-04b976210750/input/9705d4ec-4834-4005-9fa2-6736634c038c.webp",
  "prompt": "The player jumps and shoots; the ball drops through the hoop and the friends on the court cheer. Handheld camera follows the shot."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/vega-video/1.0-rtc/image-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"image": "https://static.sandbase.ai/examples/998d519a-9998-4be7-a26d-04b976210750/input/9705d4ec-4834-4005-9fa2-6736634c038c.webp",
	"prompt": "The player jumps and shoots; the ball drops through the hoop and the friends on the court cheer. Handheld camera follows the shot.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | First frame image (file or URL), up to 30 MB.  |
| `prompt` | string |  | Optional. Describe the motion and camera movement.  |
| `duration` | integer |  | Output video duration in seconds (4-15). Billed per second. default `5`; range 4–15 |
| `end_image` | string |  | Optional last frame image (file or URL), up to 30 MB.  |
| `resolution` | string |  | Output resolution. Price per second depends on resolution. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. one of: `adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"adaptive"` |

## Details

WAND Vega Video 1.0 by Tencent Cloud, a real-time tier that typically returns a 15-second clip in about 15 seconds. This endpoint animates a first frame, or a first and last frame, into a 480p–1080p video of 4 to 15 seconds.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Optional. Describe the motion and camera movement. |
| `image` | string, required | — | First frame image (file or URL), up to 30 MB. |
| `end_image` | string | — | Optional last frame image (file or URL), up to 30 MB. |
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
- A last frame needs a first frame.
- If `prompt` is empty, a neutral motion prompt is sent.

---
Machine-readable: [`catalog/models/tencent/vega-video/1.0-rtc/image-to-video.json`](../../../../../catalog/models/tencent/vega-video/1.0-rtc/image-to-video.json) · Store page: https://www.sandbase.ai/model/tencent/vega-video/1.0-rtc/image-to-video
