# Veo 3.1 Image to Video API: pricing, parameters and code examples

`google/veo3.1/image-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.8 to $4.8 per run, depending on parameters · **Modes:** async

Veo 3.1 by Google - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement, and optional audio generation.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, generate_audio=false, resolution="720p" | 0.8 |
| duration=4, generate_audio=false, resolution="1080p" | 0.8 |
| duration=4, generate_audio=false, resolution="4k" | 1.6 |
| duration=4, generate_audio=true, resolution="720p" | 1.6 |
| duration=4, generate_audio=true, resolution="1080p" | 1.6 |
| duration=4, generate_audio=true, resolution="4k" | 2.4 |
| duration=6, generate_audio=false, resolution="720p" | 1.2 |
| duration=6, generate_audio=false, resolution="1080p" | 1.2 |
| duration=6, generate_audio=false, resolution="4k" | 2.4 |
| duration=6, generate_audio=true, resolution="720p" | 2.4 |
| duration=6, generate_audio=true, resolution="1080p" | 2.4 |
| duration=6, generate_audio=true, resolution="4k" | 3.6 |
| duration=8, generate_audio=false, resolution="720p" | 1.6 |
| duration=8, generate_audio=false, resolution="1080p" | 1.6 |
| duration=8, generate_audio=false, resolution="4k" | 3.2 |
| duration=8, generate_audio=true, resolution="720p" | 3.2 |
| duration=8, generate_audio=true, resolution="1080p" | 3.2 |
| duration=8, generate_audio=true, resolution="4k" | 4.8 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "720p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "1080p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "4k" ? ((params.generate_audio ?? true) ? 0.60 : 0.40) : (0 / 0))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/veo3.1/image-to-video", "duration": 8, "generate_audio": true, "image": "https://static.sandbase.ai/examples/57f4857a-7b89-4119-a19b-3bc814240757/input/3b84edc3-8dee-4e0e-9335-98435fee53a8.jpg", "negative_prompt": "music", "prompt": "The hiker walks across the swaying bridge as fog rolls through the ravine; the camera slowly dollies back along the planks. Creaking ropes, dripping water and a stream far below.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/veo3.1/image-to-video', {'duration': 8, 'generate_audio': True, 'image': 'https://static.sandbase.ai/examples/57f4857a-7b89-4119-a19b-3bc814240757/input/3b84edc3-8dee-4e0e-9335-98435fee53a8.jpg', 'negative_prompt': 'music', 'prompt': 'The hiker walks across the swaying bridge as fog rolls through the ravine; the camera slowly dollies back along the planks. Creaking ropes, dripping water and a stream far below.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/veo3.1/image-to-video", {
  "duration": 8,
  "generate_audio": true,
  "image": "https://static.sandbase.ai/examples/57f4857a-7b89-4119-a19b-3bc814240757/input/3b84edc3-8dee-4e0e-9335-98435fee53a8.jpg",
  "negative_prompt": "music",
  "prompt": "The hiker walks across the swaying bridge as fog rolls through the ravine; the camera slowly dollies back along the planks. Creaking ropes, dripping water and a stream far below.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/veo3.1/image-to-video", sandbase.Params{
	"duration": 8,
	"generate_audio": true,
	"image": "https://static.sandbase.ai/examples/57f4857a-7b89-4119-a19b-3bc814240757/input/3b84edc3-8dee-4e0e-9335-98435fee53a8.jpg",
	"negative_prompt": "music",
	"prompt": "The hiker walks across the swaying bridge as fog rolls through the ravine; the camera slowly dollies back along the planks. Creaking ropes, dripping water and a stream far below.",
	"resolution": "720p",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for more reproducible results. range 0–4294967295 |
| `image` | string | yes | First frame of the video. 720p or higher in 16:9 or 9:16 works best.  |
| `prompt` | string | yes | The text prompt describing the video you want to generate  |
| `duration` | integer |  | Duration of the generated video in seconds. one of: `4`, `6`, `8`; default `8` |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input image. one of: `16:9`, `9:16` |
| `generate_audio` | boolean |  | Generate synchronized audio. Videos without audio are cheaper. default `true` |
| `negative_prompt` | string |  | What to avoid in the video.  |

## Details

Veo 3.1 image-to-video, Google's highest-quality video model. `image` becomes the first frame and the prompt directs motion, camera, and sound for a 4–8 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `duration` | 4 / 6 / 8 | 8 | Output length in seconds. |
| `resolution` | `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` | — | Output frame shape. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects; turning it off lowers the rate. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer 0–4294967295 | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds, Google's list price. With audio: $0.40 at 720p, $0.40 at 1080p, $0.60 at 4k. Without audio: $0.20 / $0.20 / $0.40 respectively.

| Output | 720p | 1080p | 4k |
|---|---|---|---|
| 4s with audio | $1.60 | $1.60 | $2.40 |
| 6s with audio | $2.40 | $2.40 | $3.60 |
| 8s with audio (default) | $3.20 | $3.20 | $4.80 |
| 8s without audio | $1.60 | $1.60 | $3.20 |

Failed runs are not charged.

### Prompting

- Describe what moves and what the audio should be, not what is already visible.
- Match `aspect_ratio` to the input image.

### Limits

- One input image; use first-last-frame-to-video to control the ending.
- Use Veo 3.1 Fast for cheaper drafts.

### Also on SandBase

Other Veo 3.1 endpoints: `google/veo3.1/text-to-video`, `google/veo3.1/first-last-frame-to-video`, `google/veo3.1/reference-to-video`, `google/veo3.1/video-extend`, `google/veo3.1/fast/text-to-video`, `google/veo3.1/lite/text-to-video`.

---
Machine-readable: [`catalog/models/google/veo3.1/image-to-video.json`](../../../../catalog/models/google/veo3.1/image-to-video.json) · Store page: https://www.sandbase.ai/model/google/veo3.1/image-to-video
