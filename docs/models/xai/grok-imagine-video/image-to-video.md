# Grok Imagine Video Image to Video API: pricing, parameters and code examples

`xai/grok-imagine-video/image-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.052 to $1.052 per run, depending on parameters · **Modes:** async

Grok Imagine Video Image to Video by xAI animates an image, used as the first frame, into a 1 to 15 second clip with native audio from a text prompt, at 480p or 720p in 7 aspect ratios.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, resolution="480p" | 0.052 |
| duration=1, resolution="720p" | 0.072 |
| duration=6, resolution="480p" | 0.302 |
| duration=6, resolution="720p" | 0.422 |
| duration=15, resolution="480p" | 0.752 |
| duration=15, resolution="720p" | 1.052 |

Formula: `(params.duration ?? 6) * ((params.resolution ?? "720p") == "480p" ? 0.05 : 0.07) + 0.002`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xai/grok-imagine-video/image-to-video", "image": "https://static.sandbase.ai/examples/f044c9ae-db59-43ac-a737-59b5480873ae/input/0e57dfa7-564f-4ae5-bd6c-f33aa4fd6580.png", "prompt": "Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xai/grok-imagine-video/image-to-video', {'image': 'https://static.sandbase.ai/examples/f044c9ae-db59-43ac-a737-59b5480873ae/input/0e57dfa7-564f-4ae5-bd6c-f33aa4fd6580.png', 'prompt': 'Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xai/grok-imagine-video/image-to-video", {
  "image": "https://static.sandbase.ai/examples/f044c9ae-db59-43ac-a737-59b5480873ae/input/0e57dfa7-564f-4ae5-bd6c-f33aa4fd6580.png",
  "prompt": "Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xai/grok-imagine-video/image-to-video", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/f044c9ae-db59-43ac-a737-59b5480873ae/input/0e57dfa7-564f-4ae5-bd6c-f33aa4fd6580.png",
	"prompt": "Medieval knight in ornate armor walking through a mystical forest, bioluminescent plants pulsing with light, ancient stone ruins overgrown with glowing vines, over-the-shoulder camera, dark fantasy aesthetic, volumetric fog and Lumen lighting",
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

$0.07 per output second at 720p and $0.05 at 480p, plus $0.002 per request.

| Output | 480p | 720p |
|---|---|---|
| 6s (default) | $0.302 | $0.422 |
| 10s | $0.502 | $0.702 |
| 15s | $0.752 | $1.052 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### Also on SandBase

Other Grok Imagine Video endpoints: `xai/grok-imagine-video/text-to-video`, `xai/grok-imagine-video/reference-to-video`, `xai/grok-imagine-video/video-edit`, `xai/grok-imagine-video/video-extend`, `xai/grok-imagine-video/1.5/text-to-video` (1.5, newer).

---
Machine-readable: [`catalog/models/xai/grok-imagine-video/image-to-video.json`](../../../../catalog/models/xai/grok-imagine-video/image-to-video.json) · Store page: https://www.sandbase.ai/model/xai/grok-imagine-video/image-to-video
