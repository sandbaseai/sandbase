# PixVerse V5 Transition API: pricing, parameters and code examples

`pixverse/v5/transition` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.225 to $1.2 per run, depending on parameters · **Modes:** async

PixVerse V5 transition generates a 5 or 8 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p.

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
  -d '{"model": "pixverse/v5/transition", "aspect_ratio": "16:9", "end_image": "https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/3d23e1d7-b38c-45f7-b7ab-bfe4e731ac61.jpg", "first_image": "https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/cd0b7e95-0ba7-46f6-9bbd-df2ae765ef43.jpg", "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v5/transition', {'aspect_ratio': '16:9', 'end_image': 'https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/3d23e1d7-b38c-45f7-b7ab-bfe4e731ac61.jpg', 'first_image': 'https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/cd0b7e95-0ba7-46f6-9bbd-df2ae765ef43.jpg', 'prompt': 'The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v5/transition", {
  "aspect_ratio": "16:9",
  "end_image": "https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/3d23e1d7-b38c-45f7-b7ab-bfe4e731ac61.jpg",
  "first_image": "https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/cd0b7e95-0ba7-46f6-9bbd-df2ae765ef43.jpg",
  "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v5/transition", sandbase.Params{
	"aspect_ratio": "16:9",
	"end_image": "https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/3d23e1d7-b38c-45f7-b7ab-bfe4e731ac61.jpg",
	"first_image": "https://static.sandbase.ai/examples/e71bc61d-1bc0-4780-8026-a21bd3d78b57/input/cd0b7e95-0ba7-46f6-9bbd-df2ae765ef43.jpg",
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

PixVerse V5 transition generates a 5 or 8 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p.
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
| 5s (default) | $0.225 | $0.225 | $0.30 | $0.60 |
| 8s | $0.45 | $0.45 | $0.60 | $1.20 |
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: `pixverse/v5/effects`, `pixverse/v5/image-to-video`, `pixverse/v5/text-to-video`, `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v5/transition.json`](../../../../catalog/models/pixverse/v5/transition.json) · Store page: https://www.sandbase.ai/model/pixverse/v5/transition
