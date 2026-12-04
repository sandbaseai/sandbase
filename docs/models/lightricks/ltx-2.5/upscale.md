# Ltx 2.5 Upscale API: pricing, parameters and code examples

`lightricks/ltx-2.5/upscale` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.4 per call · **Modes:** async

Ltx 2.5 Upscale by Lightricks upscales an H.264 or HEVC video of up to 200 MB, with a short side of at least 480 pixels, to a target resolution of 1080p, 4K, or 8K.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * ((params.resolution ?? '1080p') == '1080p' ? 0.08 : (params.resolution ?? '1080p') == '4k' ? 0.30 : 1.20)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.5/upscale", "resolution": "4k", "video": "https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.5/upscale', {'resolution': '4k', 'video': 'https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("lightricks/ltx-2.5/upscale", {
  "resolution": "4k",
  "video": "https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "lightricks/ltx-2.5/upscale", sandbase.Params{
	"resolution": "4k",
	"video": "https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | URL of an H.264 or HEVC video, at most 200 MB. Input must have at least 2 frames and 1 fps, a short side of at least 480 pixels, a long side at most 7680 and short side at most 4320 pixels. Maximum frames: 2401 for…  |
| `resolution` | string |  | Target output resolution. one of: `1080p`, `4k`, `8k`; default `"1080p"` |

## Details

LTX 2.5 Upscale by Lightricks upscales a video to 1080p, 4K, or 8K. The output keeps the input audio in stereo and rounds the frame rate to a whole number.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | H.264 or HEVC, at most 200 MB, at least 2 frames and 1 fps. Short side 480–4320 px, long side at most 7680 px. |
| `resolution` | `1080p` / `4k` / `8k` | `1080p` | Target output resolution. |

Maximum input length by target: 2,401 frames for 1080p, 601 frames for 4K, 241 frames for 8K.

### Billing

Per second of input video, by target resolution.

| Input | 1080p | 4K | 8K |
|---|---|---|---|
| per second | $0.08 | $0.30 | $1.20 |
| 5s | $0.40 | $1.50 | $6.00 |

Failed runs are not charged.

### Also on SandBase

Other video upscalers: `topaz/upscale/video`, `bytedance/seedvr/upscale/video`, `bria/video/increase-resolution`.

---
Machine-readable: [`catalog/models/lightricks/ltx-2.5/upscale.json`](../../../../catalog/models/lightricks/ltx-2.5/upscale.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.5/upscale
