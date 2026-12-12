# HappyWan Video API: pricing, parameters and code examples

`alibaba/happywan/video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.5 per call · **Modes:** async

HappyWan Video generates videos up to 45 seconds with native audio from text, a first/last frame, or reference images, videos, and audio.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.videos`, `usage.duration`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/video", "aspect_ratio": "16:9", "duration": 5, "prompt": "A paraglider pilot in a blue helmet runs off a grassy ridge and lifts into the air above Lake Annecy in the French Alps, the orange wing fills with wind, camera follows from behind as the turquoise lake opens below, wind rushing", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/video', {'aspect_ratio': '16:9', 'duration': 5, 'prompt': 'A paraglider pilot in a blue helmet runs off a grassy ridge and lifts into the air above Lake Annecy in the French Alps, the orange wing fills with wind, camera follows from behind as the turquoise lake opens below, wind rushing', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "prompt": "A paraglider pilot in a blue helmet runs off a grassy ridge and lifts into the air above Lake Annecy in the French Alps, the orange wing fills with wind, camera follows from behind as the turquoise lake opens below, wind rushing",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 5,
	"prompt": "A paraglider pilot in a blue helmet runs off a grassy ridge and lifts into the air above Lake Annecy in the French Alps, the orange wing fills with wind, camera follows from behind as the turquoise lake opens below, wind rushing",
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
| `image` | string |  | URL of the image used as the first frame (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB; Base64 data URIs accepted). Cannot be combined with `images`, `videos`, or `audios`.  |
| `audios` | array |  | Up to 10 reference audio URLs or Base64 data URIs (WAV or MP3; 2-45s each, 45s total, under 15MB each). Cannot be combined with `image` or `end_image`.  |
| `images` | array |  | Up to 50 reference image URLs or Base64 data URIs (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB each, 240-8000px per side). Refer to them in the prompt as Image 1, Image 2, and so on. Cannot be combined…  |
| `prompt` | string |  | Text instruction for the generated video. Optional when media is provided. default `"A cinematic tracking shot of a sailboat crossing a glowing sea at sunset"` |
| `videos` | array |  | Up to 10 reference video URLs (MP4 or MOV; 2-45s each, 45s total, 24-60 fps, under 200MB each). Cannot be combined with `image` or `end_image`.  |
| `duration` | enum |  | Output duration in seconds (2-45), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 45 seconds and billed on the actual output length. one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `end_image` | string |  | URL of the image used as the last frame (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB; Base64 data URIs accepted). Cannot be combined with `images`, `videos`, or `audios`.  |
| `resolution` | string |  | Output video resolution. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose: 16:9 for text-only requests, otherwise matching the input image. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |
| `output_format` | string |  | Container of the generated video. one of: `mp4`, `mov`; default `"mp4"` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |
| `return_last_frame` | boolean |  | Also return the last frame of the video as an image (`last_frame_url`), for chaining clips. default `false` |
| `reference_task_type` | string |  | How to use the reference media: `auto` lets the model decide, `reference` generates from the references, `edit` edits the first reference video, `extend` extends it. `edit` and `extend` need a reference video; `edit`… one of: `auto`, `reference`, `edit`, `extend`; default `"auto"` |

## Details

A single endpoint for the whole HappyWan model. Send only a prompt for text-to-video, a first/last frame for image-to-video, or any mix of reference images, videos, and audio for reference-driven generation. Clips run 2–45 seconds at 24fps with sound generated alongside the picture.

Use the form on this page, call `alibaba/happywan/video` through `/v1/run`, or use the DashScope compatible API below with the request body Alibaba Cloud documents.

### Pick an input mode

| Mode | Send | Can't combine with |
|---|---|---|
| Text | `prompt` only | — |
| Frames | `image`, optional `end_image` | `images`, `videos`, `audios` |
| References | any of `images`, `videos`, `audios` | `image`, `end_image` |

Mixing frames and references is rejected with a 400 before anything is billed. A reference video plus an edit or continuation instruction also works here; the dedicated video-edit and video-extend endpoints give those cases a simpler schema.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Up to 25,000 characters; longer prompts are truncated. |
| `image` | image URL | — | First frame. JPEG/PNG/BMP/WebP/HEIC/HEIF/TIFF/GIF, 240–8000px per side, ≤30MB. |
| `end_image` | image URL | — | Last frame; needs `image`. |
| `images` | image URL[] (≤50) | — | Referenced as Image 1, Image 2, … |
| `videos` | video URL[] (≤10) | — | MP4/MOV, 2–45s each, 45s total, 24–60fps, ≤200MB. Referenced as Video 1, … |
| `audios` | audio URL[] (≤10) | — | WAV/MP3, 2–45s each, 45s total, ≤15MB. Referenced as Audio 1, … |
| `duration` | 2–45 or `auto` | 5 | `auto` lets the model pick the length. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `adaptive` | `adaptive` follows the prompt and inputs. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

### DashScope compatible API
SandBase implements the Alibaba Cloud Model Studio (DashScope) [video generation API](https://help.aliyun.com/zh/model-studio/wan3-video-generation-api-reference) for HappyWan. Keep your DashScope client or HTTP code, change the base URL, and use your SandBase API key:

| | DashScope | SandBase |
|---|---|---|
| Base URL | `https://dashscope.aliyuncs.com/api/v1` | `https://api.sandbase.ai/dashscope/api/v1` |
| Create a task | `POST /services/aigc/video-generation/video-synthesis` | `POST /services/aigc/video-generation/video-synthesis` |
| Retrieve a task | `GET /tasks/{task_id}` | `GET /tasks/{task_id}` |
| `model` | — | `happywan` |

`happywan-prime` runs [HappyWan Prime Video](/models/alibaba/happywan/prime/video), the faster tier.

```bash
curl https://api.sandbase.ai/dashscope/api/v1/services/aigc/video-generation/video-synthesis \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-DashScope-Async: enable" \
  -d '{
    "model": "happywan",
    "input": {
      "prompt": "The courier from Image 1 runs across a rainy rooftop at night.",
      "media": [
        {"type": "reference_image", "url": "https://example.com/courier.jpg"}
      ]
    },
    "parameters": {"resolution": "720P", "ratio": "16:9", "duration": 5, "audio": true}
  }'
```

Creating a task requires `X-DashScope-Async: enable`; without it the request returns 403 `AccessDenied`. Request fields map onto this model:

| DashScope field | Notes |
|---|---|
| `input.prompt` | Send a prompt, `media`, or both. |
| `input.media[]` | `{"type", "url"}` items. `first_frame` and `last_frame` (one each) for frames; `reference_image`, `reference_video`, `reference_audio` for references. Frames and references cannot be combined. Numbering per type follows array order, as on `/v1/run`. URLs can be public HTTP(S) or `data:` URLs. |
| `parameters.resolution` | `480P` / `720P` / `1080P`. Defaults to `1080P` as on DashScope, while `/v1/run` defaults to 720p. |
| `parameters.ratio` | `adaptive` (default) / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16`. |
| `parameters.duration` | `-1` (default, the model picks the length) or 2–45 seconds. |
| `parameters.audio` | Native audio, default `true`. |
| `parameters.watermark` | Accepted and ignored; SandBase adds no watermark. |

`seed`, `prompt_extend`, and fields not listed in the DashScope reference return 400 `InvalidParameter`. A request body can be up to 32 MiB, so base64 `data:` media fits.

The response is `{"request_id": "...", "output": {"task_id": "...", "task_status": "PENDING"}}`. Poll `GET /dashscope/api/v1/tasks/{task_id}` every 10 seconds. `PENDING` and `RUNNING` mean keep polling. On `SUCCEEDED`, download `output.video_url`, a SandBase storage URL valid for 7 days. `FAILED` carries `output.code` and `output.message`. A task ID that does not belong to your organization returns `UNKNOWN`, as on DashScope. Any API key in the same organization can read the task.

DashScope calls bill exactly like `alibaba/happywan/video` on `/v1/run`, at the rates and discounts shown on this page; `duration: -1` is settled on the length actually generated, and failed tasks are not charged.

### Billing

Billed seconds are the output length plus the total length of any reference `videos` (rounded up, counted up to 45s): $0.05 at 480p, $0.10 at 720p, $0.20 at 1080p. Input images and audio are not metered. If the reference video length cannot be read, 15s is assumed.

| Request | 480p | 720p | 1080p |
|---|---|---|---|
| 5s output (default) | $0.25 | $0.50 | $1.00 |
| 10s output | $0.50 | $1.00 | $2.00 |
| 45s output | $2.25 | $4.50 | $9.00 |
| 5s output + 8s reference video | $0.65 | $1.30 | $2.60 |
| 5s output + 15s reference videos | $1.00 | $2.00 | $4.00 |

With `duration: "auto"` the run is pre-authorized at 45 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Assign each reference a role: “Image 1 is the courier, Video 1 sets the camera move, Audio 1 is her voice.”
- Numbering is per type and follows array order, so reordering `images` changes what “Image 2” means.
- Put spoken lines in quotes and name the speaker.
- HappyWan has no negative prompt; say what you want rather than what to avoid.

### Limits

- Reference video length plus output length must stay within 45 seconds.
- Up to 50 images, 10 videos (45s total), and 10 audio clips (45s total) per request.
- Older integrations that send `media: [{type, url}]` are still accepted and treated as reference images; new integrations should use the fields above.

### Also on SandBase

Other HappyWan endpoints: `alibaba/happywan/text-to-video`, `alibaba/happywan/image-to-video`, `alibaba/happywan/reference-to-video`, `alibaba/happywan/video-edit`, `alibaba/happywan/video-extend`.

---
Machine-readable: [`catalog/models/alibaba/happywan/video.json`](../../../../catalog/models/alibaba/happywan/video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/video
