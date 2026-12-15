# PixVerse V6 Transition API: pricing, parameters and code examples

`pixverse/v6/transition` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.025 to $1.725 per run, depending on parameters · **Modes:** async

PixVerse V6 transition generates a 1 to 15 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p, with optional generated audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio_switch`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, generate_audio_switch=false, resolution="360p" | 0.025 |
| duration=1, generate_audio_switch=false, resolution="540p" | 0.035 |
| duration=1, generate_audio_switch=false, resolution="720p" | 0.045 |
| duration=1, generate_audio_switch=false, resolution="1080p" | 0.09 |
| duration=1, generate_audio_switch=true, resolution="360p" | 0.035 |
| duration=1, generate_audio_switch=true, resolution="540p" | 0.045 |
| duration=1, generate_audio_switch=true, resolution="720p" | 0.06 |
| duration=1, generate_audio_switch=true, resolution="1080p" | 0.115 |
| duration=5, generate_audio_switch=false, resolution="360p" | 0.125 |
| duration=5, generate_audio_switch=false, resolution="540p" | 0.175 |
| duration=5, generate_audio_switch=false, resolution="720p" | 0.225 |
| duration=5, generate_audio_switch=false, resolution="1080p" | 0.45 |
| duration=5, generate_audio_switch=true, resolution="360p" | 0.175 |
| duration=5, generate_audio_switch=true, resolution="540p" | 0.225 |
| duration=5, generate_audio_switch=true, resolution="720p" | 0.3 |
| duration=5, generate_audio_switch=true, resolution="1080p" | 0.575 |
| duration=15, generate_audio_switch=false, resolution="360p" | 0.375 |
| duration=15, generate_audio_switch=false, resolution="540p" | 0.525 |
| duration=15, generate_audio_switch=false, resolution="720p" | 0.675 |
| duration=15, generate_audio_switch=false, resolution="1080p" | 1.35 |
| duration=15, generate_audio_switch=true, resolution="360p" | 0.525 |
| duration=15, generate_audio_switch=true, resolution="540p" | 0.675 |
| duration=15, generate_audio_switch=true, resolution="720p" | 0.9 |
| duration=15, generate_audio_switch=true, resolution="1080p" | 1.725 |

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v6/transition", "aspect_ratio": "16:9", "end_image": "https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/d12c8364-ede3-47ee-b803-b87865e4b823.jpg", "first_image": "https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/2ad43b16-3885-4f39-b032-96886a2500ab.jpg", "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v6/transition', {'aspect_ratio': '16:9', 'end_image': 'https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/d12c8364-ede3-47ee-b803-b87865e4b823.jpg', 'first_image': 'https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/2ad43b16-3885-4f39-b032-96886a2500ab.jpg', 'prompt': 'The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v6/transition", {
  "aspect_ratio": "16:9",
  "end_image": "https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/d12c8364-ede3-47ee-b803-b87865e4b823.jpg",
  "first_image": "https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/2ad43b16-3885-4f39-b032-96886a2500ab.jpg",
  "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v6/transition", sandbase.Params{
	"aspect_ratio": "16:9",
	"end_image": "https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/d12c8364-ede3-47ee-b803-b87865e4b823.jpg",
	"first_image": "https://static.sandbase.ai/examples/d9cbf1e6-5711-4dcc-835d-4ab8fbcad1f8/input/2ad43b16-3885-4f39-b032-96886a2500ab.jpg",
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
| `duration` | integer |  | The duration of the generated video in seconds. v6 supports values from 1 to 15 seconds default `5`; range 1–15 |
| `end_image` | string | yes | URL of the image to use as the last frame  |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `first_image` | string | yes | URL of the image to use as the first frame  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `1:1`, `3:4`, `2:3`, `9:16`; default `"16:9"` |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue) default `false` |

## Details

PixVerse V6 transition generates a 1 to 15 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p, with optional generated audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `first_image` | image URL, required | — | Start frame image URL. |
| `end_image` | image URL, required | — | End frame image URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | integer 1–15 | 5 | Output length in seconds. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `1:1` / `3:4` / `2:3` / `9:16` | `16:9` | Output frame shape. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per output second; the rate depends on resolution and whether audio is on:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.125 | $0.175 | $0.225 | $0.45 |
| 10s | $0.25 | $0.35 | $0.45 | $0.90 |
| 5s with audio | $0.175 | $0.225 | $0.30 | $0.575 |
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: `pixverse/v6/extend`, `pixverse/v6/image-to-video`, `pixverse/v6/max/image-to-video`, `pixverse/v6/max/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v6/transition.json`](../../../../catalog/models/pixverse/v6/transition.json) · Store page: https://www.sandbase.ai/model/pixverse/v6/transition
