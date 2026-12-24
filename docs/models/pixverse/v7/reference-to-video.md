# PixVerse V7 Reference to Video API: pricing, parameters and code examples

`pixverse/v7/reference-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.3552 per call · **Modes:** async

PixVerse V7 reference-to-video generates a 3 to 60 second clip guided by reference images, videos and audio named in the prompt, at 480p, 720p, 1080p, or 2K with optional generated audio at no extra charge.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.videos`).

Formula: `((params.duration ?? 5) + Math.min(Math.ceil(len(params.videos ?? []) > 0 ? (media_duration(params.videos) ?? 30.0) : 0.0), 30.0)) * ((params.resolution ?? "720p") == "2k" ? 0.2664 : (params.resolution ?? "720p") == "1080p" ? 0.14208 : (params.resolution ?? "720p") == "720p" ? 0.07104 : 0.03552)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v7/reference-to-video", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/1d925484-b8ad-4003-a289-dda17877f080/input/cad891a6-8f85-4820-9978-a1b40277089d.png"], "prompt": "@image1 walks slowly across a snowy field toward the camera, breath visible in the cold air. Cinematic, soft overcast light."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v7/reference-to-video', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/1d925484-b8ad-4003-a289-dda17877f080/input/cad891a6-8f85-4820-9978-a1b40277089d.png'], 'prompt': '@image1 walks slowly across a snowy field toward the camera, breath visible in the cold air. Cinematic, soft overcast light.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v7/reference-to-video", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/1d925484-b8ad-4003-a289-dda17877f080/input/cad891a6-8f85-4820-9978-a1b40277089d.png"
  ],
  "prompt": "@image1 walks slowly across a snowy field toward the camera, breath visible in the cold air. Cinematic, soft overcast light."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v7/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"images": []any{"https://static.sandbase.ai/examples/1d925484-b8ad-4003-a289-dda17877f080/input/cad891a6-8f85-4820-9978-a1b40277089d.png"},
	"prompt": "@image1 walks slowly across a snowy field toward the camera, breath visible in the cold air. Cinematic, soft overcast light.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | The same seed and the same prompt given to the same version of the model will output the same video every time.  |
| `audios` | array |  | Up to 5 voice or music clips, referred to as @audio1, @audio2, ... in the prompt. MP3, M4A or WAV, each at least 3 seconds, at most 30 seconds combined.  |
| `images` | array |  | Up to 30 reference images (characters, products, places, styles), referred to as @image1, @image2, ... in the prompt. Provide at least one image or video.  |
| `prompt` | string | yes | Describe the video and what to take from each reference. Refer to references as @image1, @image2, @video1, @audio1, ... in upload order.  |
| `videos` | array |  | Up to 5 reference videos for motion, camera movement or pacing, referred to as @video1, @video2, ... in the prompt. MP4 or MOV, each at least 3 seconds, at most 30 seconds combined. Reference video length is billed.  |
| `duration` | integer |  | The duration of the generated video in seconds, from 3 to 60. default `5`; range 3–60 |
| `resolution` | string |  | The resolution of the generated video one of: `480p`, `720p`, `1080p`, `2k`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated video. 'auto' follows the references. one of: `auto`, `16:9`, `4:3`, `3:2`, `21:9`, `1:1`, `9:16`, `3:4`, `2:3`; default `"auto"` |
| `generate_audio_switch` | boolean |  | Generate dialogue, effects and ambience with the video. No extra charge. default `false` |

## Details

PixVerse V7 reference-to-video generates a 3 to 60 second clip from a prompt guided by reference images, videos and audio, at 480p, 720p, 1080p or 2K, with optional generated audio at no extra charge.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the shot and what to take from each reference, using @image1, @video1, @audio1, ... in upload order. |
| `images` | image URL list | — | Up to 30 references for characters, products, places or style. |
| `videos` | video URL list | — | Up to 5 references for motion, camera or pacing. Each at least 3 s, 30 s combined. |
| `audios` | audio URL list | — | Up to 5 voice or music clips. Each at least 3 s, 30 s combined. |
| `aspect_ratio` | `auto` / `16:9` / `4:3` / `3:2` / `21:9` / `1:1` / `9:16` / `3:4` / `2:3` | `auto` | `auto` follows the references. |
| `resolution` | `480p` / `720p` / `1080p` / `2k` | `720p` | Sets the price tier. |
| `duration` | integer 3–60 | 5 | Output length in seconds. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |

Provide at least one image or video reference.

### Billing

You pay per billable second: the output duration plus the combined length of reference videos, rounded up to a whole second (at most 30 s of reference video). The rate depends on resolution:

| Billable seconds | 480p | 720p | 1080p | 2k |
|---|---|---|---|---|
| 5 s output, image references (default) | $0.1776 | $0.3552 | $0.7104 | $1.332 |
| 5 s output + 5 s reference video | $0.3552 | $0.7104 | $1.4208 | $2.664 |

Reference images, reference audio and generated audio add no charge. Failed runs are not charged.

### Also on SandBase

Related: `pixverse/v7/image-to-video`, `pixverse/v7/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v7/reference-to-video.json`](../../../../catalog/models/pixverse/v7/reference-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v7/reference-to-video
