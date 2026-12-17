# HappyWan Prime Video Edit API: pricing, parameters and code examples

`alibaba/happywan/prime/video-edit` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.12 per call · **Modes:** async

HappyWan Prime Video Edit restyles or modifies an input video from a text instruction, optionally guided by reference images and audio, keeping the original length.

## Pricing

- Depends on parameters (`params.dynamic_range`, `params.resolution`, `params.video`, `usage.duration`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/video-edit", "prompt": "Change Video 1 to golden sunset light with long warm reflections on the river, and make the boat bright red, keep the rowers and camera move the same", "video": "https://static.sandbase.ai/examples/cebaffe2-1499-43a2-9c71-608f642ef13d/input/9e03c56c-4aec-4f79-aa4a-ed2013c293c2.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/video-edit', {'prompt': 'Change Video 1 to golden sunset light with long warm reflections on the river, and make the boat bright red, keep the rowers and camera move the same', 'video': 'https://static.sandbase.ai/examples/cebaffe2-1499-43a2-9c71-608f642ef13d/input/9e03c56c-4aec-4f79-aa4a-ed2013c293c2.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/prime/video-edit", {
  "prompt": "Change Video 1 to golden sunset light with long warm reflections on the river, and make the boat bright red, keep the rowers and camera move the same",
  "video": "https://static.sandbase.ai/examples/cebaffe2-1499-43a2-9c71-608f642ef13d/input/9e03c56c-4aec-4f79-aa4a-ed2013c293c2.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/prime/video-edit", sandbase.Params{
	"prompt": "Change Video 1 to golden sunset light with long warm reflections on the river, and make the boat bright red, keep the rowers and camera move the same",
	"video": "https://static.sandbase.ai/examples/cebaffe2-1499-43a2-9c71-608f642ef13d/input/9e03c56c-4aec-4f79-aa4a-ed2013c293c2.mp4",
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
| `prompt` | string | yes | Text instruction describing the editing. Refer to the input video as Video 1 and to reference images or audio as Image 1, Audio 1, and so on.  |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `dynamic_range` | string |  | 4K only. Omit or use default for SDR. Select hdr for HDR. 4K supports MP4 output only. one of: `sdr`, `hdr`, `default` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Change an existing clip with a sentence: restyle it, swap a subject or prop, or rework the setting. Optional reference images and audio guide the change. The result keeps the length and framing of the source.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. MP4/MOV, 2–45s, 24–60fps, 240–4096px per side, ≤200MB. |
| `images` | image URL[] (≤50) | — | Referenced as Image 1, Image 2, … |
| `audios` | audio URL[] (≤10) | — | WAV/MP3, 2–45s each, 45s total, ≤15MB. Referenced as Audio 1, … |
| `resolution` | `480p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `dynamic_range` | `sdr` / `hdr` | — | Optional for `4k`. Omit or pass `default` for SDR. Omit at other resolutions. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

There is no `duration` field; the output is as long as the source.

### Billing

For 4K output through `/v1/run`, set `"resolution": "4k"`. SDR is the default. Add `"dynamic_range": "hdr"` for HDR. Output is MP4.

4K output costs $0.466398 per second for SDR and $0.537065 per second for HDR. Video input costs $0.279839 per second for either 4K mode.

Billing counts the source clip as input and the edited output, which has the same length. Each source second bills $0.1088 at 480p, $0.224 at 720p, $0.448 at 1080p (output rate plus the 60% input rate). References are not metered.

| Source clip | 480p | 720p | 1080p |
|---|---|---|---|
| 2s | $0.2176 | $0.448 | $0.896 |
| 5s | $0.544 | $1.12 | $2.24 |
| 10s | $1.088 | $2.24 | $4.48 |
| 15s | $1.632 | $3.36 | $6.72 |

The quote shown before submission assumes a 5-second source ($1.12 at 720p); the final charge uses the measured length. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Lead with the change and state what must stay: “turn the scene into clay animation; keep her face and the camera motion”.
- Refer to the source as Video 1 and to references as Image 1 or Audio 1.
- Draft at 480p; edits cost twice the source length.

### Limits

- The output aspect ratio follows the source video.
- To add new footage after the clip, use video-extend.

### Also on SandBase

Other HappyWan Prime endpoints: `alibaba/happywan/prime/video` (all modes in one schema), `alibaba/happywan/prime/text-to-video`, `alibaba/happywan/prime/image-to-video`, `alibaba/happywan/prime/reference-to-video`, `alibaba/happywan/prime/video-extend`. Standard tier: `alibaba/wan/3.0/video-edit`.

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/video-edit.json`](../../../../../catalog/models/alibaba/happywan/prime/video-edit.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/video-edit
