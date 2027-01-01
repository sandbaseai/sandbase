# HappyWan Prime Video API: pricing, parameters and code examples

`alibaba/happywan/prime/video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappywan%2Fprime%2Fvideo#inspect)

**Price:** variable (reference: $0.7) · **Modes:** async

HappyWan Prime Video generates videos up to 45 seconds with native audio from text, a first/last frame, or reference images, videos, and audio.

## Pricing

- Depends on parameters (`params.duration`, `params.dynamic_range`, `params.resolution`, `params.videos`, `usage.duration`).

Formula: see the JSON record.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Fprime%2Fvideo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Fprime%2Fvideo#sdk) first. Choose one example. Live calls may use quota or credits.

**Input combinations**

- With image or end_image, omit images, videos and audios or leave those arrays empty.
- At 4k, use mp4 if setting output_format.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/video", "aspect_ratio": "16:9", "duration": 5, "prompt": "Low tracking shot of a Kenyan long-distance runner in a green vest running along a red dirt road through the highlands at sunrise, dust lifting behind her shoes, acacia trees and distant zebras on the plain, steady breathing and footsteps", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/video', {'aspect_ratio': '16:9', 'duration': 5, 'prompt': 'Low tracking shot of a Kenyan long-distance runner in a green vest running along a red dirt road through the highlands at sunrise, dust lifting behind her shoes, acacia trees and distant zebras on the plain, steady breathing and footsteps', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happywan/prime/video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "prompt": "Low tracking shot of a Kenyan long-distance runner in a green vest running along a red dirt road through the highlands at sunrise, dust lifting behind her shoes, acacia trees and distant zebras on the plain, steady breathing and footsteps",
  "resolution": "720p"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "alibaba/happywan/prime/video", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 5,
		"prompt": "Low tracking shot of a Kenyan long-distance runner in a green vest running along a red dirt road through the highlands at sunrise, dust lifting behind her shoes, acacia trees and distant zebras on the plain, steady breathing and footsteps",
		"resolution": "720p",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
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
| `resolution` | string |  | Output video resolution. one of: `480p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose: 16:9 for text-only requests, otherwise matching the input image. `UHD` and `DCI` require `4k`. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `UHD`, `DCI` |
| `dynamic_range` | string |  | 4K only. Omit or use default for SDR. Select hdr for HDR. 4K supports MP4 output only. one of: `sdr`, `hdr`, `default` |
| `output_format` | string |  | Container of the generated video. one of: `mp4`, `mov`; default `"mp4"` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |
| `return_last_frame` | boolean |  | Also return the last frame of the video as an image (`last_frame_url`), for chaining clips. default `false` |
| `reference_task_type` | string |  | How to use the reference media: `auto` lets the model decide, `reference` generates from the references, `edit` edits the first reference video, `extend` extends it. `edit` and `extend` need a reference video; `edit`… one of: `auto`, `reference`, `edit`, `extend`; default `"auto"` |

## Details

A single endpoint for the whole HappyWan model. Send only a prompt for text-to-video, a first/last frame for image-to-video, or any mix of reference images, videos, and audio for reference-driven generation. Clips run 2–45 seconds at 24fps with sound generated alongside the picture.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

Use the form on this page, call `alibaba/happywan/prime/video` through `/v1/run`, or use the DashScope compatible API below with the request body Alibaba Cloud documents.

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
| `resolution` | `480p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `dynamic_range` | `sdr` / `hdr` | — | Optional for `4k`. Omit or pass `default` for SDR. Omit at other resolutions. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` / `UHD` / `DCI` | `adaptive` | `adaptive` follows the prompt and inputs. `UHD` (16:9) and `DCI` (17:9) require `4k`. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

### DashScope compatible API
SandBase implements the Alibaba Cloud Model Studio (DashScope) [video generation API](https://help.aliyun.com/zh/model-studio/wan3-video-generation-api-reference) for HappyWan. Keep your DashScope client or HTTP code, change the base URL, and use your SandBase API key:

| | DashScope | SandBase |
|---|---|---|
| Base URL | `https://dashscope.aliyuncs.com/api/v1` | `https://api.sandbase.ai/dashscope/api/v1` |
| Create a task | `POST /services/aigc/video-generation/video-synthesis` | `POST /services/aigc/video-generation/video-synthesis` |
| Retrieve a task | `GET /tasks/{task_id}` | `GET /tasks/{task_id}` |
| `model` | — | `happywan-prime` |

`happywan-preview` is accepted as an alias of `happywan-prime`. `happywan` runs [HappyWan Video](../video.md), the standard tier.

```bash
curl https://api.sandbase.ai/dashscope/api/v1/services/aigc/video-generation/video-synthesis \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-DashScope-Async: enable" \
  -d '{
    "model": "happywan-prime",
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

DashScope calls bill exactly like `alibaba/happywan/prime/video` on `/v1/run`, at the rates and discounts shown on this page; `duration: -1` is settled on the length actually generated, and failed tasks are not charged.

### Billing

For 4K output through `/v1/run`, set `"resolution": "4k"`. SDR is the default. Add `"dynamic_range": "hdr"` for HDR. Output is MP4. The DashScope-compatible endpoint supports up to 1080P.

4K output costs $0.466398 per second for SDR and $0.537065 per second for HDR. Video input costs $0.279839 per second for either 4K mode.

Output seconds bill at $0.068 at 480p, $0.14 at 720p, $0.28 at 1080p. Reference `videos` bill at the lower input rate, $0.0408 at 480p, $0.084 at 720p, $0.168 at 1080p, on their total length (rounded up, counted up to 45s). Input images and audio are not metered. If the reference video length cannot be read, 15s is assumed.

| Request | 480p | 720p | 1080p |
|---|---|---|---|
| 5s output (default) | $0.34 | $0.70 | $1.40 |
| 10s output | $0.68 | $1.40 | $2.80 |
| 45s output | $3.06 | $6.30 | $12.60 |
| 5s output + 8s reference video | $0.6664 | $1.372 | $2.744 |
| 5s output + 15s reference videos | $0.952 | $1.96 | $3.92 |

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

Other HappyWan Prime endpoints: [`alibaba/happywan/prime/text-to-video`](text-to-video.md), [`alibaba/happywan/prime/image-to-video`](image-to-video.md), [`alibaba/happywan/prime/reference-to-video`](reference-to-video.md), [`alibaba/happywan/prime/video-edit`](video-edit.md), [`alibaba/happywan/prime/video-extend`](video-extend.md). Standard tier: [`alibaba/wan/3.0/video`](../../wan/3.0/video.md).

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/video.json`](../../../../../catalog/models/alibaba/happywan/prime/video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/video
