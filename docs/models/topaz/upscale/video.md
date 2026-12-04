# Topaz Video Upscale API: pricing, parameters and code examples

`topaz/upscale/video` · video generation model · Topaz Labs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** async

Topaz Video Upscale enlarges a video 1× to 4× and cleans it up with adjustable noise, halo and compression-artifact reduction, detail recovery, film grain, and optional frame interpolation up to 60fps.

## Pricing

- Depends on parameters (`params.enhancement_model`, `params.target_fps`, `params.video`, `usage.duration`, `usage.fps`, `usage.height`, `usage.width`).

Formula: `Math.max((usage.duration ?? media_duration(params.video) ?? 0.0), 5.0) * (((usage.width ?? 0.0) * (usage.height ?? 0.0)) <= 0.0 ? 0.02 : ((usage.width * usage.height) <= 921600.0 ? 0.01 : ((usage.width * usage.height) <= 2073600.0 ? 0.02 : 0.08))) * ((usage.fps ?? (params.target_fps ?? 30.0)) >= 60.0 ? 2.0 : 1.0) * ((params.enhancement_model ?? "") == "Gaia 2" ? 0.5 : 1.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "topaz/upscale/video", "video": "https://static.sandbase.ai/examples/1e4dfe61-979e-46cb-b89b-febca05cad88/input/b80bd4f4-a0df-434c-98c9-e7f418ff0cb3.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('topaz/upscale/video', {'video': 'https://static.sandbase.ai/examples/1e4dfe61-979e-46cb-b89b-febca05cad88/input/b80bd4f4-a0df-434c-98c9-e7f418ff0cb3.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("topaz/upscale/video", {
  "video": "https://static.sandbase.ai/examples/1e4dfe61-979e-46cb-b89b-febca05cad88/input/b80bd4f4-a0df-434c-98c9-e7f418ff0cb3.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "topaz/upscale/video", sandbase.Params{
	"video": "https://static.sandbase.ai/examples/1e4dfe61-979e-46cb-b89b-febca05cad88/input/b80bd4f4-a0df-434c-98c9-e7f418ff0cb3.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `halo` | number |  | Halo reduction level (0.0-1.0). Default varies by model. range 0–1 |
| `grain` | number |  | Film grain amount (0.0-0.1). Default varies by model. range 0–0.1 |
| `noise` | number |  | Noise reduction level (0.0-1.0). Default varies by model. range 0–1 |
| `video` | string | yes | URL of the video to upscale  |
| `target_fps` | integer |  | Target FPS for frame interpolation. If set, frame interpolation will be enabled. range 16–60 |
| `H264_output` | boolean |  | Whether to use H264 codec for output video. Default is H265. default `false` |
| `compression` | number |  | Compression artifact removal level (0.0-1.0). Default varies by model. range 0–1 |
| `recover_detail` | number |  | Recover original detail level (0.0-1.0). Higher values preserve more original detail. range 0–1 |
| `upscale_factor` | number |  | Factor to upscale the video by (e.g. 2.0 doubles width and height) default `2`; range 1–4 |
| `enhancement_model` | string |  | Video enhancement model, grouped by family. Precision: Proteus fits most footage, Artemis denoises and sharpens degraded sources, Gaia HQ/CG refine rendered content, Gaia 2 handles animation and motion graphics at 2x.… one of: `Proteus`, `Artemis HQ`, `Artemis MQ`, `Artemis LQ`, `Gaia HQ`, `Gaia CG`, `Gaia 2`, `Nyx`, `Nyx Fast`, `Nyx XL`, `Nyx HF`, `Starlight Precise 2.5` …; default `"Proteus"` |

## Details

Topaz upscales and enhances video, with optional frame interpolation to 60fps.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | Video to upscale. |
| `enhancement_model` | string | Proteus | Enhancement algorithm, such as Proteus, Gaia 2, Nyx or Starlight. |
| `noise` | number 0–1 | — | Noise reduction level (0.0-1.0). |
| `upscale_factor` | number 1–4 | 2 | 1–4×. |
| `halo` | number 0–1 | — | Halo reduction level (0.0-1.0). |
| `compression` | number 0–1 | — | Compression artifact removal level (0.0-1.0). |
| `grain` | number 0–0.1 | — | Film grain amount (0.0-0.1). |
| `recover_detail` | number 0–1 | — | Recover original detail level (0.0-1.0). |
| `target_fps` | integer 16–60 | — | Interpolate to this frame rate (16–60). |
| `H264_output` | boolean | false | Whether to use H264 codec for output video. |

### Billing

Per output second (minimum 5): $0.01 up to 720p, $0.02 up to 1080p, $0.08 above; 60fps doubles the rate.

Selecting `enhancement_model` as `Gaia 2` halves these rates. For example, a 5.375-second 2560×1440 output at 24fps costs 5.375 × $0.08 × 0.5 = $0.215.

| Output | 720p | 1080p | 4K |
|---|---|---|---|
| 10s | $0.10 | $0.20 | $0.80 |

Failed runs are not charged.

### Also on SandBase

Related: `bytedance/upscaler/video`.

---
Machine-readable: [`catalog/models/topaz/upscale/video.json`](../../../../catalog/models/topaz/upscale/video.json) · Store page: https://www.sandbase.ai/model/topaz/upscale/video
