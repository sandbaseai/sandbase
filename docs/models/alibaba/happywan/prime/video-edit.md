# HappyWan Prime Video Edit API: pricing, parameters and code examples

`alibaba/happywan/prime/video-edit` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.12 per call · **Modes:** async

HappyWan Prime Video Edit restyles or modifies an input video from a text instruction, optionally guided by reference images and audio, keeping the original length. Currently powered by Alibaba Wan 3.0 Prime.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `Math.round(usage.duration ?? media_duration(params.video) ?? 5.0) * (((params.resolution ?? "720p") == "1080p" ? 0.28 : (params.resolution ?? "720p") == "480p" ? 0.068 : 0.14) + ((params.resolution ?? "720p") == "1080p" ? 0.168 : (params.resolution ?? "720p") == "480p" ? 0.0408 : 0.084))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/video-edit", "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot", "video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/video-edit', {'prompt': 'A red fox runs through a snowy forest at sunrise, cinematic tracking shot', 'video': 'https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/prime/video-edit", {
  "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
  "video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/prime/video-edit", sandbase.Params{
	"prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
	"video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed (0-2147483647) for reproducible results. Omit for a random seed; the same seed may still produce slightly different results. range 0–2147483647 |
| `video` | string | yes | URL of the input video (MP4 or MOV; 1-15 seconds, at least 16 fps, 240-4096px per side, under 100MB).  |
| `audios` | array |  | Up to 5 optional reference audio URLs (WAV or MP3; 1-15s each, 15s total, under 15MB each).  |
| `images` | array |  | Up to 10 optional reference image URLs (JPEG, PNG, BMP, or WebP; up to 20MB each). Refer to them in the prompt as Image 1, Image 2, and so on.  |
| `prompt` | string | yes | Text instruction describing the editing. Refer to the input video as Video 1 and to reference images or audio as Image 1, Audio 1, and so on.  |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `prompt_extend` | boolean |  | Let the model rewrite your prompt with an LLM before generating. Helps short prompts but adds latency. Set false to use the prompt exactly as written. default `true` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

HappyWan Prime currently runs on Alibaba Wan 3.0 Prime. Output is billed at the same per-second rate as `alibaba/wan/3.0/prime/video-edit`; the source video bills at 60% of that rate.

Change an existing clip with a sentence: restyle it, swap a subject or prop, or rework the setting. Optional reference images and audio guide the change. The result keeps the length and framing of the source.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. MP4/MOV, 1–15s, ≥16fps, 240–4096px per side, ≤100MB. |
| `images` | image URL[] (≤10) | — | Referenced as Image 1, Image 2, … |
| `audios` | audio URL[] (≤5) | — | WAV/MP3, 1–15s each, 15s total, ≤15MB. Referenced as Audio 1, … |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer 0–2147483647 | random | Fix it to compare prompt changes. |
| `prompt_extend` | boolean | true | LLM rewrites the prompt before generating. Set false to keep it verbatim. |

There is no `duration` field; the output is as long as the source.

### Billing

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
