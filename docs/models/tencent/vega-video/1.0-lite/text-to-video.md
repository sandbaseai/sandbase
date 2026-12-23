# Vega Video 1.0 Lite Text to Video API: pricing, parameters and code examples

`tencent/vega-video/1.0-lite/text-to-video` · video generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1828 to $1.731 per run, depending on parameters · **Modes:** async

Vega Video 1.0 Lite by Tencent Cloud WAND turns a text prompt into a 480p to 4K video of 4 to 15 seconds.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, resolution="480p" | 0.1828 |
| duration=4, resolution="768p" | 0.2308 |
| duration=4, resolution="1080p" | 0.3076 |
| duration=4, resolution="2k" | 0.3848 |
| duration=4, resolution="4k" | 0.4616 |
| duration=5, resolution="480p" | 0.2285 |
| duration=5, resolution="768p" | 0.2885 |
| duration=5, resolution="1080p" | 0.3845 |
| duration=5, resolution="2k" | 0.481 |
| duration=5, resolution="4k" | 0.577 |
| duration=15, resolution="480p" | 0.6855 |
| duration=15, resolution="768p" | 0.8655 |
| duration=15, resolution="1080p" | 1.1535 |
| duration=15, resolution="2k" | 1.443 |
| duration=15, resolution="4k" | 1.731 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "768p") == "480p" ? 0.0457 : ((params.resolution ?? "768p") == "1080p" ? 0.0769 : ((params.resolution ?? "768p") == "2k" ? 0.0962 : ((params.resolution ?? "768p") == "4k" ? 0.1154 : 0.0577))))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/vega-video/1.0-lite/text-to-video", "aspect_ratio": "16:9", "prompt": "A red vintage convertible drives along a coastal cliff road at golden hour; the camera tracks alongside, then rises to reveal the ocean."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/vega-video/1.0-lite/text-to-video', {'aspect_ratio': '16:9', 'prompt': 'A red vintage convertible drives along a coastal cliff road at golden hour; the camera tracks alongside, then rises to reveal the ocean.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/vega-video/1.0-lite/text-to-video", {
  "aspect_ratio": "16:9",
  "prompt": "A red vintage convertible drives along a coastal cliff road at golden hour; the camera tracks alongside, then rises to reveal the ocean."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/vega-video/1.0-lite/text-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"prompt": "A red vintage convertible drives along a coastal cliff road at golden hour; the camera tracks alongside, then rises to reveal the ocean.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Describe the scene, subject and camera movement.  |
| `duration` | integer |  | Output video duration in seconds (4-15). Billed per second. default `5`; range 4–15 |
| `resolution` | string |  | Output resolution. Price per second depends on resolution. one of: `480p`, `768p`, `1080p`, `2k`, `4k`; default `"768p"` |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"16:9"` |

## Details

WAND Vega Video 1.0 by Tencent Cloud, the cost-efficient tier with output up to 4K. This endpoint turns a text prompt into a 480p–4K video of 4 to 15 seconds.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the scene, subject and camera movement. |
| `duration` | integer | 5 | Output video duration in seconds (4-15). Billed per second. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | 16:9 | Output aspect ratio. |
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

Failed runs are not charged.

### Limits

- Duration 4–15 seconds (integer).
- Input files: images ≤ 30 MB, videos ≤ 50 MB, audio ≤ 15 MB; URLs must be publicly downloadable.
- Text prompt only.

---
Machine-readable: [`catalog/models/tencent/vega-video/1.0-lite/text-to-video.json`](../../../../../catalog/models/tencent/vega-video/1.0-lite/text-to-video.json) · Store page: https://www.sandbase.ai/model/tencent/vega-video/1.0-lite/text-to-video
