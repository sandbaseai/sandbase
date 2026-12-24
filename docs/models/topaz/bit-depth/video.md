# Topaz Bit Depth Video API: pricing, parameters and code examples

`topaz/bit-depth/video` · video generation model · Topaz Labs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.2 per call · **Modes:** async

Topaz Bit Depth converts 8-bit SDR video to 10-bit with Topaz Labs Hyperion 3, removing banding in gradients while keeping the source resolution and SDR (BT.709) color.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`, `usage.fps`, `usage.height`, `usage.width`).

Formula: `Math.ceil(usage.duration ?? media_duration(params.video) ?? 300.0) * ((((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) > 2073600.0) ? 0.52 : 0.24) * (Math.max((usage.fps ?? 30.0), 30.0) / 30.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "topaz/bit-depth/video", "video": "https://static.sandbase.ai/examples/2a5634e3-35a1-4d60-93f3-10a975202d51/input/34aed2d8-6513-4604-8bb7-e5d3ce1bbebf.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('topaz/bit-depth/video', {'video': 'https://static.sandbase.ai/examples/2a5634e3-35a1-4d60-93f3-10a975202d51/input/34aed2d8-6513-4604-8bb7-e5d3ce1bbebf.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("topaz/bit-depth/video", {
  "video": "https://static.sandbase.ai/examples/2a5634e3-35a1-4d60-93f3-10a975202d51/input/34aed2d8-6513-4604-8bb7-e5d3ce1bbebf.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "topaz/bit-depth/video", sandbase.Params{
	"video": "https://static.sandbase.ai/examples/2a5634e3-35a1-4d60-93f3-10a975202d51/input/34aed2d8-6513-4604-8bb7-e5d3ce1bbebf.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | URL of the 8-bit SDR video to convert to 10-bit. The output keeps the source resolution and frame rate.  |
| `output_format` | string |  | mp4 delivers 10-bit H.265 (Main 10, BT.709); prores delivers 10-bit ProRes 422 HQ in a .mov file. one of: `mp4`, `prores`; default `"mp4"` |
| `noise_strength` | number |  | How much noise and grain to remove, from 0 to 1. default `0`; range 0–1 |
| `quant_strength` | number |  | How much banding to remove, from 0 to 1. default `0.5`; range 0–1 |
| `max_value_increase` | number |  | How far to extend the brightest values beyond the SDR range, from 0 (off) to 1. default `0`; range 0–1 |
| `min_value_decrease` | number |  | How far to extend the darkest values beyond the SDR range, from 0 (off) to 1. default `0`; range 0–1 |
| `compression_strength` | number |  | How much compression artifacting to remove, from 0 to 1. default `0.5`; range 0–1 |

## Details

Topaz Bit Depth converts 8-bit SDR video to 10-bit with Topaz Labs Hyperion 3, removing banding in gradients while keeping the source resolution, frame rate and SDR (BT.709) color.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | 8-bit SDR source video. |
| `output_format` | `mp4` / `prores` | `mp4` | `mp4`: 10-bit H.265. `prores`: 10-bit ProRes 422 HQ (.mov). |
| `quant_strength` | number 0–1 | 0.5 | Banding reduction. |
| `noise_strength` | number 0–1 | 0 | Noise and grain removal. |
| `compression_strength` | number 0–1 | 0.5 | Compression artifact removal. |
| `max_value_increase` | number 0–1 | 0 | Extend highlights beyond the SDR range. |
| `min_value_decrease` | number 0–1 | 0 | Extend shadows beyond the SDR range. |

### Billing

You pay per second of video, rounded up to a whole second. The rate depends on the source resolution and assumes 30 fps; sources above 30 fps cost proportionally more (60 fps costs twice as much).

| Source | Per second | 5 s | 10 s | 60 s |
|---|---|---|---|---|
| up to 1080p | $0.24 | $1.20 | $2.40 | $14.40 |
| above 1080p (2K / 4K) | $0.52 | $2.60 | $5.20 | $31.20 |

Cleanup and range settings and the output format add no charge. Failed runs are not charged.

### Also on SandBase

Related: `topaz/upscale/video`.

---
Machine-readable: [`catalog/models/topaz/bit-depth/video.json`](../../../../catalog/models/topaz/bit-depth/video.json) · Store page: https://www.sandbase.ai/model/topaz/bit-depth/video
