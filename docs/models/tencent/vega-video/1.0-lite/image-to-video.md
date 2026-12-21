# Vega Video 1.0 Lite Image to Video API: pricing, parameters and code examples

`tencent/vega-video/1.0-lite/image-to-video` · video generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.184 to $3 per run, depending on parameters · **Modes:** async

Vega Video 1.0 Lite by Tencent Cloud WAND animates a first frame, or a first and last frame, into a 768p to 4K video of 4 to 15 seconds.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, resolution="768p" | 0.184 |
| duration=4, resolution="1080p" | 0.28 |
| duration=4, resolution="2k" | 0.48 |
| duration=4, resolution="4k" | 0.8 |
| duration=5, resolution="768p" | 0.23 |
| duration=5, resolution="1080p" | 0.35 |
| duration=5, resolution="2k" | 0.6 |
| duration=5, resolution="4k" | 1 |
| duration=15, resolution="768p" | 0.69 |
| duration=15, resolution="1080p" | 1.05 |
| duration=15, resolution="2k" | 1.8 |
| duration=15, resolution="4k" | 3 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "768p") == "1080p" ? 0.070 : ((params.resolution ?? "768p") == "2k" ? 0.120 : ((params.resolution ?? "768p") == "4k" ? 0.200 : 0.046)))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/vega-video/1.0-lite/image-to-video", "image": "<image>"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/vega-video/1.0-lite/image-to-video', {'image': '<image>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/vega-video/1.0-lite/image-to-video", {
  "image": "<image>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/vega-video/1.0-lite/image-to-video", sandbase.Params{
	"image": "<image>",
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
| `resolution` | string |  | Output resolution. Price per second depends on resolution. one of: `768p`, `1080p`, `2k`, `4k`; default `"768p"` |
| `aspect_ratio` | string |  | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. one of: `adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"adaptive"` |

## Details

WAND Vega Video 1.0 by Tencent Cloud, the cost-efficient tier with output up to 4K. This endpoint animates a first frame, or a first and last frame, into a 768p–4K video of 4 to 15 seconds.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Optional. Describe the motion and camera movement. |
| `image` | string, required | — | First frame image (file or URL), up to 30 MB. |
| `end_image` | string | — | Optional last frame image (file or URL), up to 30 MB. |
| `duration` | integer | 5 | Output video duration in seconds (4-15). Billed per second. |
| `aspect_ratio` | `adaptive` / `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | adaptive | Output aspect ratio. adaptive follows the input material; with several inputs it falls back to 16:9. |
| `resolution` | `768p` / `1080p` / `2k` / `4k` | 768p | Output resolution. Price per second depends on resolution. |

### Billing

Billed per output second by resolution. The quote uses the requested `duration`.

| Resolution | Per second | 5s clip |
|---|---|---|
| 768p | $0.046 | $0.230 |
| 1080p | $0.070 | $0.350 |
| 2K | $0.120 | $0.600 |
| 4K | $0.200 | $1.000 |

Failed runs are not charged.

### Limits

- Duration 4–15 seconds (integer).
- Input files: images ≤ 30 MB, videos ≤ 50 MB, audio ≤ 15 MB; URLs must be publicly downloadable.
- A last frame needs a first frame.
- If `prompt` is empty, a neutral motion prompt is sent.

---
Machine-readable: [`catalog/models/tencent/vega-video/1.0-lite/image-to-video.json`](../../../../../catalog/models/tencent/vega-video/1.0-lite/image-to-video.json) · Store page: https://www.sandbase.ai/model/tencent/vega-video/1.0-lite/image-to-video
