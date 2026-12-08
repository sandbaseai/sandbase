# Grok Imagine Video 1.5 API: pricing, parameters and code examples

`x-ai/grok-imagine-video-1.5` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.544 per call · **Modes:** async

Grok Imagine Video 1.5 by xAI makes a 1 to 15 second video with native audio, up to 1080p, from text, a first and last frame, or up to 14 reference images. Call it from this page, through /v1/run, or with the xAI Videos API at SandBase.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.544**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video-1.5", "duration": 6, "image": "https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/ef989e58-ffe5-4d46-9849-02718cf536ce.jpg", "last_frame": "https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/4aaac259-c5f2-48a5-9ade-d3f950cbbfce.jpg", "prompt": "Timelapse of the seafront from bright noon to golden sunset, people passing quickly, the umbrella closing and the pier lights coming on", "resolution": "480p"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video-1.5', {'duration': 6, 'image': 'https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/ef989e58-ffe5-4d46-9849-02718cf536ce.jpg', 'last_frame': 'https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/4aaac259-c5f2-48a5-9ade-d3f950cbbfce.jpg', 'prompt': 'Timelapse of the seafront from bright noon to golden sunset, people passing quickly, the umbrella closing and the pier lights coming on', 'resolution': '480p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video-1.5", {
  "duration": 6,
  "image": "https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/ef989e58-ffe5-4d46-9849-02718cf536ce.jpg",
  "last_frame": "https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/4aaac259-c5f2-48a5-9ade-d3f950cbbfce.jpg",
  "prompt": "Timelapse of the seafront from bright noon to golden sunset, people passing quickly, the umbrella closing and the pier lights coming on",
  "resolution": "480p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video-1.5", sandbase.Params{
	"duration": 6,
	"image": "https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/ef989e58-ffe5-4d46-9849-02718cf536ce.jpg",
	"last_frame": "https://static.sandbase.ai/examples/8857ae29-73bb-426b-bd85-c672f1205963/input/4aaac259-c5f2-48a5-9ade-d3f950cbbfce.jpg",
	"prompt": "Timelapse of the seafront from bright noon to golden sunset, people passing quickly, the umbrella closing and the pier lights coming on",
	"resolution": "480p",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string |  | Optional image to start the video from (upload or public HTTPS URL).  |
| `prompt` | string |  | Describe the scene, motion, camera and sound. Required without images.  |
| `duration` | integer |  | Output length in seconds (1-15). Billed per second. default `8`; range 1–15 |
| `last_frame` | string |  | Optional image to end the video on.  |
| `resolution` | string |  | 480p, 720p or 1080p (1080p is not available with reference images). one of: `480p`, `720p`, `1080p`; default `"480p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit it to use 16:9, or the first frame's shape when you give one. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `3:2`, `2:3`, `21:9`, `5:2` |
| `reference_images` | array |  | Up to 14 images of characters, objects or styles to keep.  |

## Details

[Grok Imagine Video 1.5](https://docs.x.ai/docs/models/grok-imagine-video-1.5) is xAI's current video model. It makes a 1 to 15 second clip with native audio, up to 1080p, from a prompt, a first frame (optionally with a last frame), or up to 14 reference images.

### Two ways to call it

This model takes two protocols. Each one has its own request and response format; do not mix them.

| | SandBase API | xAI API |
|---|---|---|
| Endpoint | `POST https://api.sandbase.ai/v1/run` | `POST https://api.sandbase.ai/grok/v1/videos/generations` |
| `model` | `x-ai/grok-imagine-video-1.5` | `grok-imagine-video-1.5` |
| Request | SandBase format: the fields in the SandBase API section below, image URLs as strings: `"image": "https://..."` | xAI format, as in [xAI's API reference](https://docs.x.ai/docs/guides/video-generations): images as objects: `"image": {"url": "https://..."}` |
| Response | SandBase format: `{"id": "...", "status": "pending"}`, then poll `GET /v1/generations/{id}` for `outputs[].url` | xAI format: `{"request_id": "..."}`, then poll `GET /grok/v1/videos/{request_id}` for `video.url` |
| Best for | The form on this page, and one request format for every SandBase model | Code already written for xAI: change the base URL to `https://api.sandbase.ai/grok/v1` and use your SandBase API key |

Both use your SandBase API key (`Authorization: Bearer $SANDBASE_API_KEY`). The SandBase API bills 85% of xAI's price (15% off); the xAI API bills xAI's price.

### SandBase API

`POST https://api.sandbase.ai/v1/run` with `"model": "x-ai/grok-imagine-video-1.5"` and the fields below at the top level of the JSON body. Guide the video with text only, a first frame (with an optional last frame), or reference images; frames and reference images can be combined. The form on this page sends the same request.

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Scene, motion, camera and sound. Required for text only. |
| `image` | image URL (string) | — | First frame. |
| `last_frame` | image URL (string) | — | Last frame. |
| `reference_images` | list of image URLs (strings), up to 14 | — | Characters, objects or styles to keep. |
| `duration` | integer 1–15 | 8 | Output length in seconds. |
| `resolution` | `480p` / `720p` / `1080p` | `480p` | 1080p is not available with reference images. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `3:2` / `2:3` / `21:9` / `5:2` | 16:9, or the first frame's shape | Output shape. |

#### Example

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "x-ai/grok-imagine-video-1.5", "prompt": "The cat turns its head and yawns", "image": "https://example.com/cat.jpg", "duration": 6, "resolution": "720p"}'
```

The response is `{"id": "...", "status": "pending", "model": "x-ai/grok-imagine-video-1.5"}`. Poll `GET https://api.sandbase.ai/v1/generations/{id}` every 5 to 10 seconds until `status` is `completed` or `failed`:

```json
{"id": "...", "status": "completed", "model": "x-ai/grok-imagine-video-1.5", "outputs": [{"content_type": "video/mp4", "url": "https://media.cloudflarestorages.net/files/.../0.mp4"}]}
```

### xAI API

Requests and responses follow [xAI's API reference](https://docs.x.ai/docs/guides/video-generations) field by field, so the xAI SDK and existing xAI code work after changing the base URL. Use xAI's field names and formats here, not the SandBase fields above.

| | xAI | SandBase |
|---|---|---|
| Base URL | `https://api.x.ai/v1` | `https://api.sandbase.ai/grok/v1` |
| Create | `POST /videos/generations` | `POST /videos/generations` |
| Retrieve | `GET /videos/{request_id}` | `GET /videos/{request_id}` |
| model | `grok-imagine-video-1.5` | `grok-imagine-video-1.5` |

```bash
curl https://api.sandbase.ai/grok/v1/videos/generations \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "grok-imagine-video-1.5", "prompt": "The cat turns its head and yawns", "image": {"url": "https://example.com/cat.jpg"}, "duration": 6, "resolution": "720p"}'
```

The response is `{"request_id": "..."}`. Poll `GET https://api.sandbase.ai/grok/v1/videos/{request_id}` every 5 to 10 seconds; `pending` means keep polling:

```json
{"status": "done", "model": "grok-imagine-video-1.5", "video": {"url": "https://...", "duration": 6}, "usage": {"cost_in_usd_ticks": 8500000000}}
```

`cost_in_usd_ticks` is the charge in units of 1/10,000,000,000 USD. `failed` and `expired` are final and are not billed.

The xAI API also takes `keyframes` and `reference_audios` for this model. `output` and `storage_options` are not supported. Media can be public HTTPS or `data:` URLs.

### Billing

The prices below are xAI's and apply to the xAI API (`/grok/v1`). The SandBase API (`/v1/run`) charges 85% of them (15% off). Per output second: $0.08 at 480p, $0.14 at 720p, $0.25 at 1080p. Each input image (first frame, last frame, reference image) adds $0.01. Failed runs are not billed.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 6s | $0.48 | $0.84 | $1.50 |
| 8s (default) | $0.64 | $1.12 | $2.00 |
| 15s | $1.20 | $2.10 | $3.75 |

### One mode at a time

These SandBase API models take one mode each:

- [Grok Imagine Video 1.5 Text to Video](/models/x-ai/grok-imagine-video/1.5/text-to-video)
- [Grok Imagine Video 1.5 Image to Video](/models/x-ai/grok-imagine-video/1.5/image-to-video)
- [Grok Imagine Video 1.5 Reference to Video](/models/x-ai/grok-imagine-video/1.5/reference-to-video)

### Learn more

- [xAI video generation guide](https://docs.x.ai/docs/guides/video-generations): the official request and response reference for the xAI API.
- [Grok Imagine Video 1.5 Lite](/models/x-ai/grok-imagine-video-1.5-lite): from $0.02 per second.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video-1.5.json`](../../../catalog/models/x-ai/grok-imagine-video-1.5.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video-1.5
