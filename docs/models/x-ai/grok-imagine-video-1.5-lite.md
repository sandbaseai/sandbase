# Grok Imagine Video 1.5 Lite API: pricing, parameters and code examples

`x-ai/grok-imagine-video-1.5-lite` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.136 per call · **Modes:** async

Grok Imagine Video 1.5 Lite by xAI makes a 1 to 15 second video with native audio, up to 1080p, from text or a first frame, from $0.02 per second. Call it from this page, through /v1/run, or with the xAI Videos API at SandBase.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.136**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video-1.5-lite", "aspect_ratio": "16:9", "duration": 6, "prompt": "A tumbleweed rolls down the dusty main street of an empty Arizona ghost town, wooden saloon doors creak in the wind, wide static shot", "resolution": "480p"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video-1.5-lite', {'aspect_ratio': '16:9', 'duration': 6, 'prompt': 'A tumbleweed rolls down the dusty main street of an empty Arizona ghost town, wooden saloon doors creak in the wind, wide static shot', 'resolution': '480p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video-1.5-lite", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "prompt": "A tumbleweed rolls down the dusty main street of an empty Arizona ghost town, wooden saloon doors creak in the wind, wide static shot",
  "resolution": "480p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video-1.5-lite", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 6,
	"prompt": "A tumbleweed rolls down the dusty main street of an empty Arizona ghost town, wooden saloon doors creak in the wind, wide static shot",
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
| `prompt` | string |  | Describe the scene, motion, camera and sound. Required without a first frame.  |
| `duration` | integer |  | Output length in seconds (1-15). Billed per second. default `8`; range 1–15 |
| `resolution` | string |  | 480p, 720p or 1080p. one of: `480p`, `720p`, `1080p`; default `"480p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit it to use 16:9, or the first frame's shape when you give one. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `3:2`, `2:3`, `21:9`, `5:2` |

## Details

Grok Imagine Video 1.5 Lite is the low-cost version of [Grok Imagine Video 1.5](/models/x-ai/grok-imagine-video-1.5), from $0.02 per second. It makes a 1 to 15 second clip with native audio from a prompt or a first frame, up to 1080p.

### Two ways to call it

This model takes two protocols. Each one has its own request and response format; do not mix them.

| | SandBase API | xAI API |
|---|---|---|
| Endpoint | `POST https://api.sandbase.ai/v1/run` | `POST https://api.sandbase.ai/grok/v1/videos/generations` |
| `model` | `x-ai/grok-imagine-video-1.5-lite` | `grok-imagine-video-1.5-lite` |
| Request | SandBase format: the fields in the SandBase API section below, image URLs as strings: `"image": "https://..."` | xAI format, as in [xAI's API reference](https://docs.x.ai/docs/guides/video-generations): images as objects: `"image": {"url": "https://..."}` |
| Response | SandBase format: `{"id": "...", "status": "pending"}`, then poll `GET /v1/generations/{id}` for `outputs[].url` | xAI format: `{"request_id": "..."}`, then poll `GET /grok/v1/videos/{request_id}` for `video.url` |
| Best for | The form on this page, and one request format for every SandBase model | Code already written for xAI: change the base URL to `https://api.sandbase.ai/grok/v1` and use your SandBase API key |

Both use your SandBase API key (`Authorization: Bearer $SANDBASE_API_KEY`). The SandBase API bills 85% of xAI's price (15% off); the xAI API bills xAI's price.

### SandBase API

`POST https://api.sandbase.ai/v1/run` with `"model": "x-ai/grok-imagine-video-1.5-lite"` and the fields below at the top level of the JSON body. The form on this page sends the same request.

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Scene, motion, camera and sound. Required without a first frame. |
| `image` | image URL (string) | — | First frame. |
| `duration` | integer 1–15 | 8 | Output length in seconds. |
| `resolution` | `480p` / `720p` / `1080p` | `480p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `3:2` / `2:3` / `21:9` / `5:2` | 16:9, or the first frame's shape | Output shape. |

Reference images, a last frame, keyframes and reference audio are not available on Lite.

#### Example

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "x-ai/grok-imagine-video-1.5-lite", "prompt": "A red fox runs through deep snow", "duration": 8, "resolution": "720p"}'
```

The response is `{"id": "...", "status": "pending", "model": "x-ai/grok-imagine-video-1.5-lite"}`. Poll `GET https://api.sandbase.ai/v1/generations/{id}` every 5 to 10 seconds until `status` is `completed` or `failed`:

```json
{"id": "...", "status": "completed", "model": "x-ai/grok-imagine-video-1.5-lite", "outputs": [{"content_type": "video/mp4", "url": "https://media.cloudflarestorages.net/files/.../0.mp4"}]}
```

### xAI API

Requests and responses follow [xAI's API reference](https://docs.x.ai/docs/guides/video-generations) field by field, so the xAI SDK and existing xAI code work after changing the base URL. Use xAI's field names and formats here, not the SandBase fields above.

| | xAI | SandBase |
|---|---|---|
| Base URL | `https://api.x.ai/v1` | `https://api.sandbase.ai/grok/v1` |
| Create | `POST /videos/generations` | `POST /videos/generations` |
| Retrieve | `GET /videos/{request_id}` | `GET /videos/{request_id}` |
| model | `grok-imagine-video-1.5-lite` | `grok-imagine-video-1.5-lite` |

```bash
curl https://api.sandbase.ai/grok/v1/videos/generations \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "grok-imagine-video-1.5-lite", "prompt": "A red fox runs through deep snow", "duration": 8, "resolution": "720p"}'
```

The response is `{"request_id": "..."}`. Poll `GET https://api.sandbase.ai/grok/v1/videos/{request_id}` every 5 to 10 seconds; `pending` means keep polling:

```json
{"status": "done", "model": "grok-imagine-video-1.5-lite", "video": {"url": "https://...", "duration": 8}, "usage": {"cost_in_usd_ticks": 2400000000}}
```

`cost_in_usd_ticks` is the charge in units of 1/10,000,000,000 USD. `failed` and `expired` are final and are not billed.

A first frame is `"image": {"url": "https://..."}`. `output` and `storage_options` are not supported. Media can be public HTTPS or `data:` URLs.

### Billing

The prices below are xAI's and apply to the xAI API (`/grok/v1`). The SandBase API (`/v1/run`) charges 85% of them (15% off). Per output second: $0.02 at 480p, $0.03 at 720p, $0.14 at 1080p. A first frame adds $0.01. Failed runs are not billed.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 8s (default) | $0.16 | $0.24 | $1.12 |
| 15s | $0.30 | $0.45 | $2.10 |

### One mode at a time

These SandBase API models take one mode each:

- [Grok Imagine Video 1.5 Lite Text to Video](/models/x-ai/grok-imagine-video/1.5/lite/text-to-video)
- [Grok Imagine Video 1.5 Lite Image to Video](/models/x-ai/grok-imagine-video/1.5/lite/image-to-video)

### Learn more

- [xAI video generation guide](https://docs.x.ai/docs/guides/video-generations): the official request and response reference for the xAI API.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video-1.5-lite.json`](../../../catalog/models/x-ai/grok-imagine-video-1.5-lite.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video-1.5-lite
