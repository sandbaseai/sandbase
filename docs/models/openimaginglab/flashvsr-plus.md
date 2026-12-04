# FlashVSR+ API: pricing, parameters and code examples

`openimaginglab/flashvsr-plus` · video generation model · openimaginglab · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.156 per call · **Modes:** async

FlashVSR+ by OpenImagingLab upscales a video 1× to 4× (capped at about 4K) with turbo, base or v1 weights, optional color correction, and the original audio kept.

## Pricing

- Depends on parameters (`params.temporal_compression`, `params.video`, `usage.duration`, `usage.height`, `usage.width`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openimaginglab/flashvsr-plus", "color_fix": true, "preserve_audio": true, "temporal_compression": 2, "upscale_factor": 2, "video": "https://static.sandbase.ai/examples/2eca5a7e-a9ce-4ee8-87fe-c14e62bf4cc0/input/8e3b2e3b-1992-4c44-82a5-c8a07a9ca355.mp4", "video_output_type": "X264 (.mp4)", "video_quality": "high"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openimaginglab/flashvsr-plus', {'color_fix': True, 'preserve_audio': True, 'temporal_compression': 2, 'upscale_factor': 2, 'video': 'https://static.sandbase.ai/examples/2eca5a7e-a9ce-4ee8-87fe-c14e62bf4cc0/input/8e3b2e3b-1992-4c44-82a5-c8a07a9ca355.mp4', 'video_output_type': 'X264 (.mp4)', 'video_quality': 'high'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openimaginglab/flashvsr-plus", {
  "color_fix": true,
  "preserve_audio": true,
  "temporal_compression": 2,
  "upscale_factor": 2,
  "video": "https://static.sandbase.ai/examples/2eca5a7e-a9ce-4ee8-87fe-c14e62bf4cc0/input/8e3b2e3b-1992-4c44-82a5-c8a07a9ca355.mp4",
  "video_output_type": "X264 (.mp4)",
  "video_quality": "high"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openimaginglab/flashvsr-plus", sandbase.Params{
	"color_fix": true,
	"preserve_audio": true,
	"temporal_compression": 2,
	"upscale_factor": 2,
	"video": "https://static.sandbase.ai/examples/2eca5a7e-a9ce-4ee8-87fe-c14e62bf4cc0/input/8e3b2e3b-1992-4c44-82a5-c8a07a9ca355.mp4",
	"video_output_type": "X264 (.mp4)",
	"video_quality": "high",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | The random seed used for the generation process.  |
| `video` | string |  | The input video to upscale.  |
| `color_fix` | boolean |  | Apply low-frequency wavelet color correction. default `false` |
| `video_quality` | string |  | Output encoding quality. one of: `low`, `medium`, `high`, `maximum`; default `"high"` |
| `preserve_audio` | boolean |  | Copy the input audio track into the output. default `true` |
| `upscale_factor` | number |  | Spatial upscaling factor. Output is capped at about 4K. default `2`; range 1–4 |
| `video_write_mode` | string |  | Output write mode. one of: `fast`, `balanced`, `small`; default `"balanced"` |
| `enhancement_model` | string |  | turbo: fastest (hybrid sliding attention). base: highest quality. v1: FlashVSR v1.1 weights with the base configuration. one of: `turbo`, `base`, `v1`; default `"turbo"` |
| `video_output_type` | string |  | Output container/codec. one of: `X264 (.mp4)`, `VP9 (.webm)`, `PRORES4444 (.mov)`, `GIF (.gif)`; default `"X264 (.mp4)"` |
| `temporal_compression` | integer |  | Input frames per latent frame. Use 2 or 1 for large motion; inference cost rises about 2x or 4x. one of: `1`, `2`, `4`; default `4` |

## Details

FlashVSR+ by OpenImagingLab upscales video by 1× to 4×, with output capped at about 4K. Choose turbo, base or v1 weights, optionally correct colors, and keep the original audio track.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openimaginglab/flashvsr-plus", "video": "https://storage.googleapis.com/falserverless/example_inputs/birefnet-video-input.mp4", "enhancement_model": "turbo", "upscale_factor": 2}'
```

The request runs asynchronously. Use the returned ID to poll `GET /v1/run/{id}` until the task completes; the video URL is returned in `outputs`.

### Parameters

| Name | Type | Default | Description |
|---|---|---|---|
| `video` | string, required | — | URL of the input video. |
| `enhancement_model` | string | `turbo` | `turbo` for speed, `base` for highest quality, or `v1` for FlashVSR v1.1 weights with the base configuration. |
| `upscale_factor` | number | 2 | Scale from 1 to 4. Output is capped at about 4K. |
| `temporal_compression` | integer | 4 | Input frames per latent frame: 1, 2 or 4. Use 2 or 1 for large motion; these cost 2× or 4× the default. |
| `seed` | integer | — | Seed used for generation. |
| `preserve_audio` | boolean | true | Copy the input audio track into the output. |
| `color_fix` | boolean | false | Apply low-frequency wavelet color correction. |
| `video_quality` | string | `high` | Encoding quality: `low`, `medium`, `high` or `maximum`. |
| `video_write_mode` | string | `balanced` | Output write mode: `fast`, `balanced` or `small`. |
| `video_output_type` | string | `X264 (.mp4)` | Container or codec: `X264 (.mp4)`, `VP9 (.webm)`, `PRORES4444 (.mov)` or `GIF (.gif)`. |

### Billing

The charge depends on output duration and pixel dimensions. Setting `temporal_compression` to 2 doubles the rate; setting it to 1 multiplies the rate by four. Failed runs are not charged.

---
Machine-readable: [`catalog/models/openimaginglab/flashvsr-plus.json`](../../../catalog/models/openimaginglab/flashvsr-plus.json) · Store page: https://www.sandbase.ai/model/openimaginglab/flashvsr-plus
