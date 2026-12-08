# Grok Imagine Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.34 per call · **Modes:** async

Grok Imagine Video by xAI makes a 1 to 15 second video with native audio at 480p or 720p from text, a first frame or up to 7 reference images, and edits or extends videos. Call it from this page, through /v1/run, or with the xAI Videos API at SandBase.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.34**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video", "aspect_ratio": "16:9", "duration": 6, "prompt": "A yellow vintage biplane flies low over endless purple lavender fields in Provence at sunset, the camera follows alongside, engine buzzing", "resolution": "480p"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video', {'aspect_ratio': '16:9', 'duration': 6, 'prompt': 'A yellow vintage biplane flies low over endless purple lavender fields in Provence at sunset, the camera follows alongside, engine buzzing', 'resolution': '480p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "prompt": "A yellow vintage biplane flies low over endless purple lavender fields in Provence at sunset, the camera follows alongside, engine buzzing",
  "resolution": "480p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 6,
	"prompt": "A yellow vintage biplane flies low over endless purple lavender fields in Provence at sunset, the camera follows alongside, engine buzzing",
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
| `duration` | integer |  | Output length in seconds (1-15, up to 10 with reference images). Billed per second. default `8`; range 1–15 |
| `resolution` | string |  | 480p or 720p. one of: `480p`, `720p`; default `"480p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit it to use 16:9, or the first frame's shape when you give one. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `3:2`, `2:3`, `21:9`, `5:2` |
| `reference_images` | array |  | Up to 7 images of characters, objects or styles to keep. Cannot be combined with a first frame; up to 10 seconds.  |

## Details

Grok Imagine Video is xAI's previous video model. It makes a 1 to 15 second clip with native audio at 480p or 720p from a prompt, a first frame, or up to 7 reference images, and it can also edit or extend an existing video. For 1080p and last frames, use [Grok Imagine Video 1.5](/models/x-ai/grok-imagine-video-1.5).

### Two ways to call it

This model takes two protocols. Each one has its own request and response format; do not mix them.

| | SandBase API | xAI API |
|---|---|---|
| Endpoint | `POST https://api.sandbase.ai/v1/run` | `POST https://api.sandbase.ai/grok/v1/videos/generations` (also `/videos/edits` and `/videos/extensions`) |
| `model` | `x-ai/grok-imagine-video` | `grok-imagine-video` |
| Request | SandBase format: the fields in the SandBase API section below, image URLs as strings: `"image": "https://..."` | xAI format, as in [xAI's API reference](https://docs.x.ai/docs/guides/video-generations): images as objects: `"image": {"url": "https://..."}` |
| Response | SandBase format: `{"id": "...", "status": "pending"}`, then poll `GET /v1/generations/{id}` for `outputs[].url` | xAI format: `{"request_id": "..."}`, then poll `GET /grok/v1/videos/{request_id}` for `video.url` |
| Best for | The form on this page, and one request format for every SandBase model | Code already written for xAI: change the base URL to `https://api.sandbase.ai/grok/v1` and use your SandBase API key |

Both use your SandBase API key (`Authorization: Bearer $SANDBASE_API_KEY`). The SandBase API bills 85% of xAI's price (15% off); the xAI API bills xAI's price.

### SandBase API

`POST https://api.sandbase.ai/v1/run` with `"model": "x-ai/grok-imagine-video"` and the fields below at the top level of the JSON body. Pick one: text only, a first frame, or reference images (a first frame and reference images cannot be combined). The form on this page sends the same request.

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Scene, motion, camera and sound. Required for text only. |
| `image` | image URL (string) | — | First frame. |
| `reference_images` | list of image URLs (strings), up to 7 | — | Characters, objects or styles to keep. Up to 10 seconds. |
| `duration` | integer 1–15 | 8 | Output length in seconds. |
| `resolution` | `480p` / `720p` | `480p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `3:2` / `2:3` / `21:9` / `5:2` | 16:9, or the first frame's shape | Output shape. |

To edit or extend a video through the SandBase API, use [Grok Imagine Video Edit](/models/x-ai/grok-imagine-video/video-edit) and [Grok Imagine Video Extend](/models/x-ai/grok-imagine-video/video-extend).

#### Example

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "x-ai/grok-imagine-video", "prompt": "The fox walks through the forest", "reference_images": ["https://example.com/fox.jpg"], "duration": 6}'
```

The response is `{"id": "...", "status": "pending", "model": "x-ai/grok-imagine-video"}`. Poll `GET https://api.sandbase.ai/v1/generations/{id}` every 5 to 10 seconds until `status` is `completed` or `failed`:

```json
{"id": "...", "status": "completed", "model": "x-ai/grok-imagine-video", "outputs": [{"content_type": "video/mp4", "url": "https://media.cloudflarestorages.net/files/.../0.mp4"}]}
```

### xAI API

Requests and responses follow [xAI's API reference](https://docs.x.ai/docs/guides/video-generations) field by field, so the xAI SDK and existing xAI code work after changing the base URL. Use xAI's field names and formats here, not the SandBase fields above.

| | xAI | SandBase |
|---|---|---|
| Base URL | `https://api.x.ai/v1` | `https://api.sandbase.ai/grok/v1` |
| Create | `POST /videos/generations` | `POST /videos/generations` |
| Edit a video | `POST /videos/edits` | `POST /videos/edits` |
| Extend a video | `POST /videos/extensions` | `POST /videos/extensions` |
| Retrieve | `GET /videos/{request_id}` | `GET /videos/{request_id}` |
| model | `grok-imagine-video` | `grok-imagine-video` |

```bash
curl https://api.sandbase.ai/grok/v1/videos/extensions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "grok-imagine-video", "prompt": "The fox keeps running into the forest", "video": {"url": "https://example.com/fox.mp4"}, "duration": 4}'
```

The response is `{"request_id": "..."}`. Poll `GET https://api.sandbase.ai/grok/v1/videos/{request_id}` every 5 to 10 seconds; `pending` means keep polling:

```json
{"status": "done", "model": "grok-imagine-video", "video": {"url": "https://...", "duration": 12}, "usage": {"cost_in_usd_ticks": 2800000000}}
```

`cost_in_usd_ticks` is the charge in units of 1/10,000,000,000 USD. `failed` and `expired` are final and are not billed.

Edits keep the source length and resolution; extensions add 2 to 10 seconds and return the full video. `output` and `storage_options` are not supported. Media can be public HTTPS or `data:` URLs.

### Billing

The prices below are xAI's and apply to the xAI API (`/grok/v1`). The SandBase API (`/v1/run`) charges 85% of them (15% off). Per output second: $0.05 at 480p, $0.07 at 720p. Each input image adds $0.002. Failed runs are not billed.

| Request | 480p | 720p |
|---|---|---|
| Generate 8s (default) | $0.40 | $0.56 |
| Generate 15s | $0.75 | $1.05 |
| Edit, per source second | $0.06 | $0.08 |
| Extend by N seconds | N × $0.05 + $0.01 per second of the source | N × $0.07 + $0.01 per second of the source |

### One mode at a time

These SandBase API models take one mode each:

- [Grok Imagine Video Text to Video](/models/x-ai/grok-imagine-video/text-to-video)
- [Grok Imagine Video Image to Video](/models/x-ai/grok-imagine-video/image-to-video)
- [Grok Imagine Video Reference to Video](/models/x-ai/grok-imagine-video/reference-to-video)
- [Grok Imagine Video Edit](/models/x-ai/grok-imagine-video/video-edit)
- [Grok Imagine Video Extend](/models/x-ai/grok-imagine-video/video-extend)

### Learn more

- [xAI video generation guide](https://docs.x.ai/docs/guides/video-generations): the official request and response reference for the xAI API.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video.json`](../../../catalog/models/x-ai/grok-imagine-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video
