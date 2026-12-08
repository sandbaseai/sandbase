# Grok Imagine Video 1.5 Lite Image to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/1.5/lite/image-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1615 per call · **Modes:** async

Grok Imagine Video 1.5 Lite, the low-cost tier of xAI's video model, animates an image into a 1-15 second video with native audio.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.1615**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/1.5/lite/image-to-video", "duration": 6, "image": "https://static.sandbase.ai/examples/e08f78ca-0329-4f21-84cf-28d28e5ff197/input/6c5e78e1-5bc7-4eb4-8afa-0ff9b62849c9.jpg", "prompt": "The burner roars and the balloon fills and slowly rises upright off the field, the crew holding the basket, dawn light growing", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/1.5/lite/image-to-video', {'duration': 6, 'image': 'https://static.sandbase.ai/examples/e08f78ca-0329-4f21-84cf-28d28e5ff197/input/6c5e78e1-5bc7-4eb4-8afa-0ff9b62849c9.jpg', 'prompt': 'The burner roars and the balloon fills and slowly rises upright off the field, the crew holding the basket, dawn light growing', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/1.5/lite/image-to-video", {
  "duration": 6,
  "image": "https://static.sandbase.ai/examples/e08f78ca-0329-4f21-84cf-28d28e5ff197/input/6c5e78e1-5bc7-4eb4-8afa-0ff9b62849c9.jpg",
  "prompt": "The burner roars and the balloon fills and slowly rises upright off the field, the crew holding the basket, dawn light growing",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/1.5/lite/image-to-video", sandbase.Params{
	"duration": 6,
	"image": "https://static.sandbase.ai/examples/e08f78ca-0329-4f21-84cf-28d28e5ff197/input/6c5e78e1-5bc7-4eb4-8afa-0ff9b62849c9.jpg",
	"prompt": "The burner roars and the balloon fills and slowly rises upright off the field, the crew holding the basket, dawn light growing",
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
| `image` | string | yes | URL of the input image for video generation.  |
| `prompt` | string | yes | Text description of desired changes or motion in the video.  |
| `duration` | integer |  | Video duration in seconds. default `6`; range 1–15 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`, `1080p`; default `"720p"` |

## Details

Grok Imagine Video 1.5 Lite image-to-video: low-cost animation of a picture into a 1–15 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 6 | Output length in seconds. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). Per output second: $0.02 at 480p, $0.03 at 720p, $0.14 at 1080p, plus $0.01 per request.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 6s (default) | $0.13 | $0.19 | $0.85 |
| 10s | $0.21 | $0.31 | $1.41 |
| 15s | $0.31 | $0.46 | $2.11 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video 1.5 Lite](/models/x-ai/grok-imagine-video-1.5-lite) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video-1.5-lite`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/1.5/lite/image-to-video.json`](../../../../../../catalog/models/x-ai/grok-imagine-video/1.5/lite/image-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/1.5/lite/image-to-video
