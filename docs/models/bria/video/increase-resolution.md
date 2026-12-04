# Video Increase Resolution API: pricing, parameters and code examples

`bria/video/increase-resolution` · video generation model · Bria · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.7 per call · **Modes:** async

Video Increase Resolution by Bria enlarges a video under 30 seconds by 2× or 4×, optionally keeping its audio, and exports to MP4, MOV, MKV, WebM, or GIF with H.264, H.265, VP9, or ProRes.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * 0.14`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bria/video/increase-resolution", "desired_increase": "4", "output_container_and_codec": "mp4_h264", "video": "https://static.sandbase.ai/examples/5ca0be1c-f675-4476-b60f-7d19128444ab/input/95fe8c25-1194-4804-b701-7b0fc16a4c1b.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bria/video/increase-resolution', {'desired_increase': '4', 'output_container_and_codec': 'mp4_h264', 'video': 'https://static.sandbase.ai/examples/5ca0be1c-f675-4476-b60f-7d19128444ab/input/95fe8c25-1194-4804-b701-7b0fc16a4c1b.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bria/video/increase-resolution", {
  "desired_increase": "4",
  "output_container_and_codec": "mp4_h264",
  "video": "https://static.sandbase.ai/examples/5ca0be1c-f675-4476-b60f-7d19128444ab/input/95fe8c25-1194-4804-b701-7b0fc16a4c1b.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bria/video/increase-resolution", sandbase.Params{
	"desired_increase": "4",
	"output_container_and_codec": "mp4_h264",
	"video": "https://static.sandbase.ai/examples/5ca0be1c-f675-4476-b60f-7d19128444ab/input/95fe8c25-1194-4804-b701-7b0fc16a4c1b.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Input video to increase resolution. Size should be less than 7680,4320 and duration less than 30s.  |
| `preserve_audio` | boolean |  | If true, audio will be preserved in the output video. default `true` |
| `desired_increase` | string |  | desired_increase factor. Options: 2x, 4x. one of: `2`, `4`; default `"2"` |
| `output_container_and_codec` | string |  | Output container and codec. Options: mp4_h265, mp4_h264, webm_vp9, mov_h265, mov_proresks, mkv_h265, mkv_h264, mkv_vp9, gif. one of: `mp4_h265`, `mp4_h264`, `webm_vp9`, `mov_h265`, `mov_proresks`, `mkv_h265`, `mkv_h264`, `mkv_vp9`, `gif`; default `"mp4_h264"` |

## Details

Bria Video Increase Resolution enlarges a video by 2× or 4×, optionally keeping its audio track, and exports it in the container and codec you choose.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | Video to enlarge. Must be under 30 seconds and smaller than 7680×4320. |
| `desired_increase` | `2` / `4` | `2` | Enlargement factor. |
| `preserve_audio` | boolean | `true` | Keep the input audio in the output. |
| `output_container_and_codec` | `mp4_h264` / `mp4_h265` / `webm_vp9` / `mov_h265` / `mov_proresks` / `mkv_h264` / `mkv_h265` / `mkv_vp9` / `gif` | `mp4_h264` | Output container and codec. |

### Billing

$0.14 per second of video.

| Output | Price |
|---|---|
| 5s | $0.70 |
| 10s | $1.40 |
| 30s | $4.20 |

Failed runs are not charged.

### Also on SandBase

Other video upscalers: `topaz/upscale/video`, `bytedance/seedvr/upscale/video`, `lightricks/ltx-2.5/upscale`.

---
Machine-readable: [`catalog/models/bria/video/increase-resolution.json`](../../../../catalog/models/bria/video/increase-resolution.json) · Store page: https://www.sandbase.ai/model/bria/video/increase-resolution
