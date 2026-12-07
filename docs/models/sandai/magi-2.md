# MAGI-2 API: pricing, parameters and code examples

`sandai/magi-2` · video generation model · Sand AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.32 to $2.4 per run, depending on parameters · **Modes:** async

MAGI-2 by Sand AI turns text, a first and last frame, or reference images, videos and audio into a 1080p video of 4 to 30 seconds with native audio. Call it from this page, through /v1/run, or with the Volcengine Ark compatible API that Sand AI documents for MAGI-2.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=4 | 0.32 |
| duration=5 | 0.4 |
| duration=30 | 2.4 |

Formula: `(params.duration ?? 5) * 0.08`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandai/magi-2", "aspect_ratio": "16:9", "audios": ["https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/9f8680a0-c8af-48b5-92c7-60eeee8c161e.wav"], "duration": 5, "prompt": "The character from @Video1 performs the same moves on a glowing stage in a futuristic arena, laser beams sweeping in time with @Audio1, crowd silhouettes below", "videos": ["https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/981d96e9-3d01-483f-b708-98844aac05df.mp4"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandai/magi-2', {'aspect_ratio': '16:9', 'audios': ['https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/9f8680a0-c8af-48b5-92c7-60eeee8c161e.wav'], 'duration': 5, 'prompt': 'The character from @Video1 performs the same moves on a glowing stage in a futuristic arena, laser beams sweeping in time with @Audio1, crowd silhouettes below', 'videos': ['https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/981d96e9-3d01-483f-b708-98844aac05df.mp4']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandai/magi-2", {
  "aspect_ratio": "16:9",
  "audios": [
    "https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/9f8680a0-c8af-48b5-92c7-60eeee8c161e.wav"
  ],
  "duration": 5,
  "prompt": "The character from @Video1 performs the same moves on a glowing stage in a futuristic arena, laser beams sweeping in time with @Audio1, crowd silhouettes below",
  "videos": [
    "https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/981d96e9-3d01-483f-b708-98844aac05df.mp4"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandai/magi-2", sandbase.Params{
	"aspect_ratio": "16:9",
	"audios": []any{"https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/9f8680a0-c8af-48b5-92c7-60eeee8c161e.wav"},
	"duration": 5,
	"prompt": "The character from @Video1 performs the same moves on a glowing stage in a futuristic arena, laser beams sweeping in time with @Audio1, crowd silhouettes below",
	"videos": []any{"https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/981d96e9-3d01-483f-b708-98844aac05df.mp4"},
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducibility (0-4294967295). Omit for a random seed. range 0–4294967295 |
| `image` | string |  | Optional first frame (upload or public HTTPS URL). Cannot be combined with reference images, videos or audio.  |
| `audios` | array |  | Up to 5 WAV/MP3 files or URLs, 2-30 s each and 30 s in total, up to 15 MB each.  |
| `images` | array |  | Up to 10 reference images (upload or public HTTPS URL), each under 30 MB. Cannot be combined with a first or last frame.  |
| `prompt` | string |  | Describe the scene, motion and sound. Up to 15,000 characters. Required when no image, video or audio is given.  |
| `videos` | array |  | Up to 5 MP4/MOV files or URLs, 2-30 s each and 30 s in total, up to 200 MB each.  |
| `duration` | integer |  | Output video duration in seconds (4-30). Billed per second. default `5`; range 4–30 |
| `end_image` | string |  | Optional last frame; requires a first frame.  |
| `watermark` | boolean |  | Add a visible watermark to the video. default `false` |
| `resolution` | string |  | Output resolution. MAGI-2 renders 1080p only. one of: `1080p`; default `"1080p"` |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"16:9"` |
| `enhance_prompt` | boolean |  | Turn prompt enhancement on or off. Omit to use the model default.  |
| `generate_audio` | boolean |  | Generate a native audio track with the video. Included in the price. default `true` |
| `omni_reference_task_type` | string |  | Optional. Only auto is supported. one of: `auto` |

## Details

[MAGI-2](https://sand.ai/blog/magi-2/) by [Sand AI](https://sand.ai/) generates a 1080p video of 4 to 30 seconds from text, a first and last frame, or reference images, videos and audio, with dialogue, sound effects and music generated together with the picture. [See MAGI-2 results](https://www.sandbase.ai/lab/ai-videos/magi-2) first if you want to judge the quality.

This one model takes your request on three APIs, with the same API key and price:
- **`/v1/run`**: SandBase's request format, with the flat fields below. The form on this page sends the same request.
- **Volcengine Ark compatible API**: the request body Sand AI documents, with a `content` array.
- **Sand AI native API**: `POST /v2/generations` with a `parts` array, for text and references.

See [Three ways to call MAGI-2](#three-ways-to-call-magi-2) to choose.
### Inputs
Pick one way to guide the video:
- **Text only**: a prompt.
- **First and last frame**: `image`, optionally `end_image`, with an optional prompt.
- **References**: up to 10 `images`, 5 `videos` and 5 `audios` (videos and audio 2 to 30 seconds each and 30 seconds in total), with an optional prompt. Refer to them in the prompt as @Image1, @Video1, @Audio1.

Frames and references cannot be combined in one request.
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Scene, motion and sound. Up to 15,000 characters. Required for text only. |
| `image` | image | — | First frame. |
| `end_image` | image | — | Last frame. Requires `image`. |
| `images` | image list, up to 10 | — | Reference images. |
| `videos` | video list, up to 5 | — | Reference videos, MP4 or MOV. |
| `audios` | audio list, up to 5 | — | Reference audio, WAV or MP3. |
| `duration` | integer 4–30 | 5 | Output length in seconds. Billed per second. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | 16:9 | Output aspect ratio. |
| `resolution` | `1080p` | 1080p | MAGI-2 renders 1080p only. |
| `generate_audio` | boolean | true | Native audio track, included in the price. |
| `seed` | integer 0–4294967295 | random | Fix the seed for reproducible results. |
| `enhance_prompt` | boolean | model default | Turn prompt enhancement on or off. |
| `watermark` | boolean | false | `true` adds a visible watermark. |
| `omni_reference_task_type` | `auto` | — | Optional. |
### Quickstart: /v1/run
Set `model` to `sandai/magi-2`. The fields you send pick the input: `prompt` alone, `image` with an optional `end_image`, or `images`, `videos` and `audios` as references.
```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sandai/magi-2",
    "prompt": "The camera moves from a clear dawn shore to sunset.",
    "image": "https://example.com/first.jpg",
    "end_image": "https://example.com/last.jpg",
    "duration": 5,
    "aspect_ratio": "16:9"
  }'
```
The response contains an `id`. Poll the run every 10 seconds until `status` is `completed`, then download `outputs[0].url`:
```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID \
  -H "Authorization: Bearer $SANDBASE_API_KEY"
```
`pending` and `running` mean keep polling. Stop when `status` is `failed` and read `error`.
### Volcengine Ark compatible API
SandBase implements Sand AI's [Ark compatibility API](https://platform.sand.ai/docs/ark-generations/) for `magi-2`. Use your SandBase API key and point the Ark SDK or HTTP client at SandBase:
| | Sand AI | SandBase |
|---|---|---|
| Base URL | `https://api.sand.ai/compatible/ark/api/v3` | `https://api.sandbase.ai/api/v3` |
| Create a task | `POST /contents/generations/tasks` | `POST /contents/generations/tasks` |
| Retrieve a task | `GET /contents/generations/tasks/{id}` | `GET /contents/generations/tasks/{id}` |
| `model` | `magi-2` | `magi-2` |
```bash
curl https://api.sandbase.ai/api/v3/contents/generations/tasks \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "magi-2",
    "content": [
      {"type": "text", "text": "The camera moves from a clear dawn shore to sunset."},
      {"type": "image_url", "role": "first_frame", "image_url": {"url": "https://example.com/first.jpg"}},
      {"type": "image_url", "role": "last_frame", "image_url": {"url": "https://example.com/last.jpg"}}
    ],
    "duration": 5,
    "ratio": "16:9",
    "resolution": "1080p"
  }'
```
In this API, `duration` (4 to 30) and `ratio` are required, either as top-level fields or as prompt suffixes such as `--rt 16:9 --dur 5`; top-level fields win. `watermark` is optional (default `false`; `true` adds a visible watermark), as in Sand AI's [China platform documentation](https://platform.sandai.cn/docs/ark-generations/). Omit the fields Sand AI lists as unsupported: any value other than `null` returns 400.

The response is `{"id": "..."}`. Poll `GET /api/v3/contents/generations/tasks/{id}` every 10 seconds. `queued` and `running` mean keep polling. On `succeeded`, download `content.video_url`; the task also reports `duration`, `framespersecond`, `resolution`, `ratio` and `generate_audio` when known. `failed`, `expired` and `cancelled` are final; failed and expired tasks carry `error.code` and `error.message`.

Requests and responses use the format in the [Sand AI documentation](https://platform.sand.ai/docs/ark-generations/). Media URLs can be public HTTPS or `data:` URLs: images JPEG, PNG, WebP, GIF, BMP, TIFF, HEIC or HEIF under 30,000,000 bytes, audio MP3 or WAV up to 15,000,000 bytes. A request body can be up to 64,000,000 bytes, of which at most 2 MiB is not media; put `model` near the start of large requests. Also note:
- `X-Request-Id` is returned only when a task is created.
- References are sent to the model grouped by type (images, then videos, then audio); the order within each type is kept.
- `sandai/magi-2` runs on one provider on every API. The per-mode models can switch providers; see below.
### Sand AI native API
SandBase also implements Sand AI's [native API](https://platform.sand.ai/docs/create-generation/) for `magi-2`. Use your SandBase API key and change the base URL; requests that pass media as HTTPS URLs stay the same:
| | Sand AI | SandBase |
|---|---|---|
| Base URL | `https://api.sand.ai` | `https://api.sandbase.ai` |
| Create a generation | `POST /v2/generations` | `POST /v2/generations` |
| Retrieve a generation | `GET /v2/generations/{id}` | `GET /v2/generations/{id}` |
| `model` | `magi-2` | `magi-2` |
```bash
curl https://api.sandbase.ai/v2/generations \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "magi-2",
    "parts": [
      {"type": "text", "text": "Keep the coastline of the reference image and animate the waves gently."},
      {"type": "reference_image", "image": {"url": "https://example.com/reference.jpg"}}
    ],
    "duration": 5,
    "aspectRatio": "16:9"
  }'
```
The response is HTTP 202 with `{"id": "..."}`. Poll `GET /v2/generations/{id}` every 10 seconds. `queued` and `processing` mean keep polling. On `succeeded`, download `output.videoUrl`; `failed` and `canceled` are final, and failed generations carry `error.code` and `error.message`. Requests, responses and error codes follow the Sand AI documentation. On SandBase:
- `parts` needs exactly one text item plus up to 10 `reference_image`, 5 `reference_video` and 5 `reference_audio` items. The native API has no first or last frame; use `/v1/run` or the Ark compatible API for frames.
- Pass media as public HTTPS URLs. Uploaded asset IDs (`assetId`, `asset://`) are not supported.
- References are sent to the model grouped by type (images, then videos, then audio); the order within each type is kept.
- The video URL does not expire, so `urlExpiresAt` is `null`. Generation IDs are UUID strings, not integers; treat them as opaque. The request body is limited to 4 MiB. Rate limits follow your SandBase organization.
### Billing
$0.08 per second of output video, with native audio included in the price. Resolution is fixed at 1080p. Failed runs are not billed.
| Output length | Price |
|---|---|
| 4s | $0.32 |
| 5s (default) | $0.40 |
| 10s | $0.80 |
| 30s | $2.40 |
### Three ways to call MAGI-2
All three APIs run this model and make the same video at the same price.
| | `/v1/run` | Ark compatible API | Sand AI native API |
|---|---|---|---|
| Request | `POST /v1/run` with flat fields | `POST /api/v3/contents/generations/tasks` with a `content` array | `POST /v2/generations` with a `parts` array |
| `model` | `sandai/magi-2` | `magi-2` | `magi-2` |
| Inputs | Text, first and last frame, or references | Text, first and last frame, or references | Text and references |
| Result | `GET /v1/run/{id}`, then `outputs[0].url` | `GET /api/v3/contents/generations/tasks/{id}`, then `content.video_url` | `GET /v2/generations/{id}`, then `output.videoUrl` |
| Best for | New integrations and apps that call other SandBase models | Code already written for Sand AI's Ark API or the Ark SDK | Code already written for Sand AI's native API |
| Price | $0.08 per second | $0.08 per second | $0.08 per second |
This model runs on one provider. If you need a switch to another provider when one is unavailable, call the per-mode models on `/v1/run`: [Text to Video](/models/sandai/magi-2/text-to-video), [Image to Video](/models/sandai/magi-2/image-to-video), [Reference to Video](/models/sandai/magi-2/reference-to-video). [Compare the APIs on the MAGI-2 page](/models/magi-2).
### See what MAGI-2 can do
- [MAGI-2 videos from X](https://www.sandbase.ai/lab/ai-videos/magi-2): the most-liked MAGI-2 clips, credited to the people who made them. Short films, ads and anime.
- Open a SandBase API model page above to see its examples.
### Learn more
- [Sand AI Ark compatibility API](https://platform.sand.ai/docs/ark-generations/): the official request and response reference, to compare with SandBase.
- [Sand AI Ark compatibility API (China)](https://platform.sandai.cn/docs/ark-generations/): the China platform version, which documents `watermark`.
- [MAGI-2 announcement from Sand AI](https://sand.ai/blog/magi-2/): model overview and release notes.
- [Sand AI](https://sand.ai/): the team behind MAGI-2.

---
Machine-readable: [`catalog/models/sandai/magi-2.json`](../../../catalog/models/sandai/magi-2.json) · Store page: https://www.sandbase.ai/model/sandai/magi-2
