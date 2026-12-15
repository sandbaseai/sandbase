# PixVerse V4.5 Transition API: pricing, parameters and code examples

`pixverse/v4.5/transition` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.15 to $0.8 per run, depending on parameters · **Modes:** async

PixVerse V4.5 transition generates a 5 or 8 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.15 |
| duration=5, resolution="540p" | 0.15 |
| duration=5, resolution="720p" | 0.2 |
| duration=5, resolution="1080p" | 0.4 |
| duration=8, resolution="360p" | 0.3 |
| duration=8, resolution="540p" | 0.3 |
| duration=8, resolution="720p" | 0.4 |
| duration=8, resolution="1080p" | 0.8 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.40 : (params.resolution ?? "720p") == "720p" ? 0.20 : 0.15) * ((params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v4.5/transition", "aspect_ratio": "16:9", "end_image": "https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/6a7e37ca-b855-4067-92e0-5f3f6f44409d.jpg", "first_image": "https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/2a5162aa-11de-4101-86ad-7a4b1547fb9a.jpg", "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v4.5/transition', {'aspect_ratio': '16:9', 'end_image': 'https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/6a7e37ca-b855-4067-92e0-5f3f6f44409d.jpg', 'first_image': 'https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/2a5162aa-11de-4101-86ad-7a4b1547fb9a.jpg', 'prompt': 'The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v4.5/transition", {
  "aspect_ratio": "16:9",
  "end_image": "https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/6a7e37ca-b855-4067-92e0-5f3f6f44409d.jpg",
  "first_image": "https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/2a5162aa-11de-4101-86ad-7a4b1547fb9a.jpg",
  "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v4.5/transition", sandbase.Params{
	"aspect_ratio": "16:9",
	"end_image": "https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/6a7e37ca-b855-4067-92e0-5f3f6f44409d.jpg",
	"first_image": "https://static.sandbase.ai/examples/3069d650-7234-40b2-bbdc-2d55f38d059d/input/2a5162aa-11de-4101-86ad-7a4b1547fb9a.jpg",
	"prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles",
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
| `style` | string |  | The style of the generated video one of: `anime`, `3d_animation`, `clay`, `comic`, `cyberpunk` |
| `prompt` | string | yes | The prompt for the transition  |
| `duration` | integer |  | The duration of the generated video in seconds one of: `5`, `8`; default `5` |
| `end_image` | string | yes | URL of the image to use as the last frame  |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `first_image` | string | yes | URL of the image to use as the first frame  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |

## Details

PixVerse V4.5 transition generates a 5 or 8 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `first_image` | image URL, required | — | Start frame image URL. |
| `end_image` | image URL, required | — | End frame image URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` | 5 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.15 | $0.15 | $0.20 | $0.40 |
| 8s | $0.30 | $0.30 | $0.40 | $0.80 |
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: `pixverse/v4.5/effects`, `pixverse/v4.5/image-to-video`, `pixverse/v4.5/image-to-video/fast`, `pixverse/v4.5/text-to-video`, `pixverse/v6/image-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v4.5/transition.json`](../../../../catalog/models/pixverse/v4.5/transition.json) · Store page: https://www.sandbase.ai/model/pixverse/v4.5/transition
