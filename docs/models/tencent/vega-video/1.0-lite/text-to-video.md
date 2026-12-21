# Vega Video 1.0 Lite Text to Video API: pricing, parameters and code examples

`tencent/vega-video/1.0-lite/text-to-video` · video generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.184 to $3 per run, depending on parameters · **Modes:** async

Vega Video 1.0 Lite by Tencent Cloud WAND turns a text prompt into a 768p to 4K video of 4 to 15 seconds.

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
  -d '{"model": "tencent/vega-video/1.0-lite/text-to-video", "prompt": "A cat walks through a garden as the camera slowly pushes in."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/vega-video/1.0-lite/text-to-video', {'prompt': 'A cat walks through a garden as the camera slowly pushes in.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/vega-video/1.0-lite/text-to-video", {
  "prompt": "A cat walks through a garden as the camera slowly pushes in."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/vega-video/1.0-lite/text-to-video", sandbase.Params{
	"prompt": "A cat walks through a garden as the camera slowly pushes in.",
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
| `resolution` | string |  | Output resolution. Price per second depends on resolution. one of: `768p`, `1080p`, `2k`, `4k`; default `"768p"` |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"16:9"` |

## Details

WAND Vega Video 1.0 by Tencent Cloud, the cost-efficient tier with output up to 4K. This endpoint turns a text prompt into a 768p–4K video of 4 to 15 seconds.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the scene, subject and camera movement. |
| `duration` | integer | 5 | Output video duration in seconds (4-15). Billed per second. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | 16:9 | Output aspect ratio. |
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
- Text prompt only.

---
Machine-readable: [`catalog/models/tencent/vega-video/1.0-lite/text-to-video.json`](../../../../../catalog/models/tencent/vega-video/1.0-lite/text-to-video.json) · Store page: https://www.sandbase.ai/model/tencent/vega-video/1.0-lite/text-to-video
