# PixVerse V5 Image to Video API: pricing, parameters and code examples

`pixverse/v5/image-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.225 to $1.2 per run, depending on parameters · **Modes:** async

PixVerse V5 image-to-video animates a first-frame image into a 5 or 8 second clip from a text prompt at 360p to 1080p, with style presets.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.225 |
| duration=5, resolution="540p" | 0.225 |
| duration=5, resolution="720p" | 0.3 |
| duration=5, resolution="1080p" | 0.6 |
| duration=8, resolution="360p" | 0.45 |
| duration=8, resolution="540p" | 0.45 |
| duration=8, resolution="720p" | 0.6 |
| duration=8, resolution="1080p" | 1.2 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.60 : (params.resolution ?? "720p") == "720p" ? 0.30 : 0.225) * ((params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v5/image-to-video", "image": "https://static.sandbase.ai/examples/0b146c84-d004-4b23-aa59-4210dc525ae5/input/bdd3b7f5-dd4f-4e1f-98da-405d9cbb07f9.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v5/image-to-video', {'image': 'https://static.sandbase.ai/examples/0b146c84-d004-4b23-aa59-4210dc525ae5/input/bdd3b7f5-dd4f-4e1f-98da-405d9cbb07f9.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v5/image-to-video", {
  "image": "https://static.sandbase.ai/examples/0b146c84-d004-4b23-aa59-4210dc525ae5/input/bdd3b7f5-dd4f-4e1f-98da-405d9cbb07f9.png",
  "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v5/image-to-video", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/0b146c84-d004-4b23-aa59-4210dc525ae5/input/bdd3b7f5-dd4f-4e1f-98da-405d9cbb07f9.png",
	"prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | The same seed and the same prompt given to the same version of the model will output the same video every time.  |
| `image` | string | yes | URL of the image to use as the first frame  |
| `style` | string |  | The style of the generated video one of: `anime`, `3d_animation`, `clay`, `comic`, `cyberpunk` |
| `prompt` | string | yes | Prompt  |
| `duration` | integer |  | The duration of the generated video in seconds. 8s videos cost double. 1080p videos are limited to 5 seconds one of: `5`, `8`; default `5` |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |

## Details

PixVerse V5 image-to-video animates a first-frame image into a 5 or 8 second clip from a text prompt at 360p to 1080p, with style presets.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` | 5 | Output length in seconds. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.225 | $0.225 | $0.30 | $0.60 |
| 8s | $0.45 | $0.45 | $0.60 | $1.20 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: `pixverse/v5/effects`, `pixverse/v5/text-to-video`, `pixverse/v5/transition`, `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v5/image-to-video.json`](../../../../catalog/models/pixverse/v5/image-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v5/image-to-video
