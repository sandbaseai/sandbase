# HappyWan Video Extend API: pricing, parameters and code examples

`alibaba/happywan/video-extend` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $2 per call · **Modes:** async

Wan 3.0 Video Extend continues an input video forward from a text instruction, optionally guided by reference images and audio, with native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.video`, `usage.duration`).

Formula: `((params.duration ?? 5) == "auto" ? Math.round(usage.duration ?? 45.0) : (params.duration ?? 5)) * ((params.resolution ?? "720p") == "1080p" ? 0.2 : (params.resolution ?? "720p") == "480p" ? 0.05 : 0.1) + Math.ceil(Math.min(media_duration(params.video) ?? 15.0, 45.0)) * ((params.resolution ?? "720p") == "1080p" ? 0.2 : (params.resolution ?? "720p") == "480p" ? 0.05 : 0.1)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/video-extend", "duration": 5, "prompt": "Extend Video 1: the beekeeper opens the hive and lifts out a frame of golden honeycomb covered with bees, holding it up to the light", "video": "https://static.sandbase.ai/examples/c0d9c87d-42e5-431c-8bcf-dd46cc70b643/input/98f6cfe4-1411-4f09-8b43-51ebd5145c1a.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/video-extend', {'duration': 5, 'prompt': 'Extend Video 1: the beekeeper opens the hive and lifts out a frame of golden honeycomb covered with bees, holding it up to the light', 'video': 'https://static.sandbase.ai/examples/c0d9c87d-42e5-431c-8bcf-dd46cc70b643/input/98f6cfe4-1411-4f09-8b43-51ebd5145c1a.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/video-extend", {
  "duration": 5,
  "prompt": "Extend Video 1: the beekeeper opens the hive and lifts out a frame of golden honeycomb covered with bees, holding it up to the light",
  "video": "https://static.sandbase.ai/examples/c0d9c87d-42e5-431c-8bcf-dd46cc70b643/input/98f6cfe4-1411-4f09-8b43-51ebd5145c1a.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/video-extend", sandbase.Params{
	"duration": 5,
	"prompt": "Extend Video 1: the beekeeper opens the hive and lifts out a frame of golden honeycomb covered with bees, holding it up to the light",
	"video": "https://static.sandbase.ai/examples/c0d9c87d-42e5-431c-8bcf-dd46cc70b643/input/98f6cfe4-1411-4f09-8b43-51ebd5145c1a.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | URL of the input video (MP4 or MOV; 2-45 seconds, 24-60 fps, 240-4096px per side, under 200MB).  |
| `audios` | array |  | Up to 10 optional reference audio URLs or Base64 data URIs (WAV or MP3; 2-45s each, 45s total, under 15MB each).  |
| `images` | array |  | Up to 50 optional reference image URLs or Base64 data URIs (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB each). Refer to them in the prompt as Image 1, Image 2, and so on.  |
| `prompt` | string | yes | Text instruction describing the extension. Refer to the input video as Video 1 and to reference images or audio as Image 1, Audio 1, and so on.  |
| `duration` | enum |  | Duration of the extension in seconds (2-45), or `auto` to let the model choose. The input video length plus this duration must not exceed 45 seconds. `auto` is pre-authorized at 45 seconds and billed on the actual… one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Continue a clip past its last frame. The model carries over the subject, look, and camera language of the source and generates the next beat you describe. The response contains the new segment only, so you can cut it onto the original yourself.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. MP4/MOV, 2–45s, 24–60fps, 240–4096px per side, ≤200MB. |
| `images` | image URL[] (≤50) | — | Referenced as Image 1, Image 2, … |
| `audios` | audio URL[] (≤10) | — | WAV/MP3, 2–45s each, 45s total, ≤15MB. Referenced as Audio 1, … |
| `duration` | 2–45 or `auto` | 5 | Length of the new segment. Source + duration ≤ 45s. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

The aspect ratio always follows the source, so there is no `aspect_ratio` field.

### Billing

Billed seconds are the source clip length (rounded up) plus the new segment: $0.05 at 480p, $0.10 at 720p, $0.20 at 1080p per second. References are not metered. If the source length cannot be read, 15s is assumed, which is also what the listed starting price uses.

| Source + new segment | 480p | 720p | 1080p |
|---|---|---|---|
| 5s + 5s | $0.50 | $1.00 | $2.00 |
| 10s + 5s | $0.75 | $1.50 | $3.00 |
| 15s + 5s (default) | $1.00 | $2.00 | $4.00 |
| 15s + 30s | $2.25 | $4.50 | $9.00 |

With `duration: "auto"` the run is pre-authorized at 45 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Describe what happens next, not what the source already shows: “Extend Video 1 forward: the baker carries the tray to the oven and the camera follows.”
- Mention the subject and direction of movement again if continuity matters.
- Keep the source short when you need a long extension; both count toward 45 seconds.

### Limits

- The returned video is the extension only; the source is not included.
- To change the existing footage instead, use video-edit.

### Also on SandBase

Other HappyWan endpoints: `alibaba/happywan/video` (all modes in one schema), `alibaba/happywan/text-to-video`, `alibaba/happywan/image-to-video`, `alibaba/happywan/reference-to-video`, `alibaba/happywan/video-edit`.

---
Machine-readable: [`catalog/models/alibaba/happywan/video-extend.json`](../../../../catalog/models/alibaba/happywan/video-extend.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/video-extend
