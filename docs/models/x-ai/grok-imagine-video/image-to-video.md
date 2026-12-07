# Grok Imagine Video Image to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/image-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.3587 per call · **Modes:** async

Grok Imagine Video is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and professional-grade video output.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.3587**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/image-to-video", "prompt": "Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting", "image": "https://static.sandbase.ai/examples/xai/grok-imagine-video/image-to-video/input_image_0.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/image-to-video', {'prompt': 'Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting', 'image': 'https://static.sandbase.ai/examples/xai/grok-imagine-video/image-to-video/input_image_0.png'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/image-to-video", {
  "prompt": "Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting",
  "image": "https://static.sandbase.ai/examples/xai/grok-imagine-video/image-to-video/input_image_0.png"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/image-to-video", sandbase.Params{
	"prompt": "Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting",
	"image": "https://static.sandbase.ai/examples/xai/grok-imagine-video/image-to-video/input_image_0.png",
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
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input image. one of: `16:9`, `4:3`, `3:2`, `1:1`, `2:3`, `3:4`, `9:16` |

## Details

Grok Imagine Video image-to-video: animate a picture into a 1–15 second clip with native audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 6 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `4:3` / `3:2` / `1:1` / `2:3` / `3:4` / `9:16` | — | Output frame shape. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). $0.07 per output second at 720p and $0.05 at 480p, plus $0.002 per request.

| Output | 480p | 720p |
|---|---|---|
| 6s (default) | $0.302 | $0.422 |
| 10s | $0.502 | $0.702 |
| 15s | $0.752 | $1.052 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video](/models/x-ai/grok-imagine-video) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/image-to-video.json`](../../../../catalog/models/x-ai/grok-imagine-video/image-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/image-to-video
