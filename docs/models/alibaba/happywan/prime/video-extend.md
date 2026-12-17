# HappyWan Prime Video Extend API: pricing, parameters and code examples

`alibaba/happywan/prime/video-extend` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.96 per call · **Modes:** async

HappyWan Prime Video Extend continues an input video forward from a text instruction, optionally guided by reference images and audio, with native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.dynamic_range`, `params.resolution`, `params.video`, `usage.duration`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/video-extend", "duration": 5, "prompt": "Extend Video 1: the bulldog turns around and trots through the open French door into a warm apartment, wagging its tail", "video": "https://static.sandbase.ai/examples/0bada606-8a72-40e8-8ef2-27890626e80e/input/45ecc1de-9b8b-4301-bf0c-467816c4b2d0.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/video-extend', {'duration': 5, 'prompt': 'Extend Video 1: the bulldog turns around and trots through the open French door into a warm apartment, wagging its tail', 'video': 'https://static.sandbase.ai/examples/0bada606-8a72-40e8-8ef2-27890626e80e/input/45ecc1de-9b8b-4301-bf0c-467816c4b2d0.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/prime/video-extend", {
  "duration": 5,
  "prompt": "Extend Video 1: the bulldog turns around and trots through the open French door into a warm apartment, wagging its tail",
  "video": "https://static.sandbase.ai/examples/0bada606-8a72-40e8-8ef2-27890626e80e/input/45ecc1de-9b8b-4301-bf0c-467816c4b2d0.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/prime/video-extend", sandbase.Params{
	"duration": 5,
	"prompt": "Extend Video 1: the bulldog turns around and trots through the open French door into a warm apartment, wagging its tail",
	"video": "https://static.sandbase.ai/examples/0bada606-8a72-40e8-8ef2-27890626e80e/input/45ecc1de-9b8b-4301-bf0c-467816c4b2d0.mp4",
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
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `dynamic_range` | string |  | 4K only. Omit or use default for SDR. Select hdr for HDR. 4K supports MP4 output only. one of: `sdr`, `hdr`, `default` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Continue a clip past its last frame. The model carries over the subject, look, and camera language of the source and generates the next beat you describe. The response contains the new segment only, so you can cut it onto the original yourself.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. MP4/MOV, 2–45s, 24–60fps, 240–4096px per side, ≤200MB. |
| `images` | image URL[] (≤50) | — | Referenced as Image 1, Image 2, … |
| `audios` | audio URL[] (≤10) | — | WAV/MP3, 2–45s each, 45s total, ≤15MB. Referenced as Audio 1, … |
| `duration` | 2–45 or `auto` | 5 | Length of the new segment. Source + duration ≤ 45s. |
| `resolution` | `480p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `dynamic_range` | `sdr` / `hdr` | — | Optional for `4k`. Omit or pass `default` for SDR. Omit at other resolutions. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

The aspect ratio always follows the source, so there is no `aspect_ratio` field.

### Billing

For 4K output through `/v1/run`, set `"resolution": "4k"`. SDR is the default. Add `"dynamic_range": "hdr"` for HDR. Output is MP4.

4K output costs $0.466398 per second for SDR and $0.537065 per second for HDR. Video input costs $0.279839 per second for either 4K mode.

The new segment bills at $0.068 at 480p, $0.14 at 720p, $0.28 at 1080p per second; the source clip (rounded up) bills at the lower input rate, $0.0408 at 480p, $0.084 at 720p, $0.168 at 1080p. References are not metered. If the source length cannot be read, 15s is assumed, which is also what the listed starting price uses.

| Source + new segment | 480p | 720p | 1080p |
|---|---|---|---|
| 5s + 5s | $0.544 | $1.12 | $2.24 |
| 10s + 5s | $0.748 | $1.54 | $3.08 |
| 15s + 5s (default) | $0.952 | $1.96 | $3.92 |
| 15s + 30s | $2.652 | $5.46 | $10.92 |

With `duration: "auto"` the run is pre-authorized at 45 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Describe what happens next, not what the source already shows: “Extend Video 1 forward: the baker carries the tray to the oven and the camera follows.”
- Mention the subject and direction of movement again if continuity matters.
- Keep the source short when you need a long extension; both count toward 45 seconds.

### Limits

- The returned video is the extension only; the source is not included.
- To change the existing footage instead, use video-edit.

### Also on SandBase

Other HappyWan Prime endpoints: `alibaba/happywan/prime/video` (all modes in one schema), `alibaba/happywan/prime/text-to-video`, `alibaba/happywan/prime/image-to-video`, `alibaba/happywan/prime/reference-to-video`, `alibaba/happywan/prime/video-edit`. Standard tier: `alibaba/wan/3.0/video-extend`.

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/video-extend.json`](../../../../../catalog/models/alibaba/happywan/prime/video-extend.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/video-extend
