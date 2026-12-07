# HappyWan Prime Video Extend API: pricing, parameters and code examples

`alibaba/happywan/prime/video-extend` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.96 per call · **Modes:** async

HappyWan Prime Video Extend continues an input video forward from a text instruction, optionally guided by reference images and audio, with native audio. Currently powered by Alibaba Wan 3.0 Prime.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.video`, `usage.duration`).

Formula: `((params.duration ?? 5) == "auto" ? Math.round(usage.duration ?? 30.0) : (params.duration ?? 5)) * ((params.resolution ?? "720p") == "1080p" ? 0.28 : (params.resolution ?? "720p") == "480p" ? 0.068 : 0.14) + Math.ceil(Math.min(media_duration(params.video) ?? 15.0, 15.0)) * ((params.resolution ?? "720p") == "1080p" ? 0.168 : (params.resolution ?? "720p") == "480p" ? 0.0408 : 0.084)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/video-extend", "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot", "video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/video-extend', {'prompt': 'A red fox runs through a snowy forest at sunrise, cinematic tracking shot', 'video': 'https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/prime/video-extend", {
  "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
  "video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260402/ldnfdf/wan2.7-videoedit-style-change.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/prime/video-extend", sandbase.Params{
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
| `prompt` | string | yes | Text instruction describing the extension. Refer to the input video as Video 1 and to reference images or audio as Image 1, Audio 1, and so on.  |
| `duration` | enum |  | Duration of the extension in seconds (2-30), or `auto` to let the model choose. The input video length plus this duration must not exceed 30 seconds. `auto` is pre-authorized at 30 seconds and billed on the actual… one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `prompt_extend` | boolean |  | Let the model rewrite your prompt with an LLM before generating. Helps short prompts but adds latency. Set false to use the prompt exactly as written. default `true` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

HappyWan Prime currently runs on Alibaba Wan 3.0 Prime. Output is billed at the same per-second rate as `alibaba/wan/3.0/prime/video-extend`. Input video bills at 60% of that rate.

Continue a clip past its last frame. The model carries over the subject, look, and camera language of the source and generates the next beat you describe. The response contains the new segment only, so you can cut it onto the original yourself.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. MP4/MOV, 1–15s, ≥16fps, 240–4096px per side, ≤100MB. |
| `images` | image URL[] (≤10) | — | Referenced as Image 1, Image 2, … |
| `audios` | audio URL[] (≤5) | — | WAV/MP3, 1–15s each, 15s total, ≤15MB. Referenced as Audio 1, … |
| `duration` | 2–30 or `auto` | 5 | Length of the new segment. Source + duration ≤ 30s. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer 0–2147483647 | random | Fix it to compare prompt changes. |
| `prompt_extend` | boolean | true | LLM rewrites the prompt before generating. Set false to keep it verbatim. |

The aspect ratio always follows the source, so there is no `aspect_ratio` field.

### Billing

The new segment bills at $0.068 at 480p, $0.14 at 720p, $0.28 at 1080p per second; the source clip (rounded up) bills at the lower input rate, $0.0408 at 480p, $0.084 at 720p, $0.168 at 1080p. References are not metered. If the source length cannot be read, 15s is assumed, which is also what the listed starting price uses.

| Source + new segment | 480p | 720p | 1080p |
|---|---|---|---|
| 5s + 5s | $0.544 | $1.12 | $2.24 |
| 10s + 5s | $0.748 | $1.54 | $3.08 |
| 15s + 5s (default) | $0.952 | $1.96 | $3.92 |
| 15s + 15s | $1.632 | $3.36 | $6.72 |

With `duration: "auto"` the run is pre-authorized at 30 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Describe what happens next, not what the source already shows: “Extend Video 1 forward: the baker carries the tray to the oven and the camera follows.”
- Mention the subject and direction of movement again if continuity matters.
- Keep the source short when you need a long extension; both count toward 30 seconds.

### Limits

- The returned video is the extension only; the source is not included.
- To change the existing footage instead, use video-edit.

### Also on SandBase

Other HappyWan Prime endpoints: `alibaba/happywan/prime/video` (all modes in one schema), `alibaba/happywan/prime/text-to-video`, `alibaba/happywan/prime/image-to-video`, `alibaba/happywan/prime/reference-to-video`, `alibaba/happywan/prime/video-edit`. Standard tier: `alibaba/wan/3.0/video-extend`.

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/video-extend.json`](../../../../../catalog/models/alibaba/happywan/prime/video-extend.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/video-extend
