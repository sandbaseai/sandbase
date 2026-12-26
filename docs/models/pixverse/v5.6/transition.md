# PixVerse V5.6 Transition API: pricing, parameters and code examples

`pixverse/v5.6/transition` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.35 to $2.4 per run, depending on parameters · **Modes:** async

PixVerse V5.6 transition generates a 5, 8 or 10 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p, with optional generated audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio_switch`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, generate_audio_switch=false, resolution="360p" | 0.35 |
| duration=5, generate_audio_switch=false, resolution="540p" | 0.35 |
| duration=5, generate_audio_switch=false, resolution="720p" | 0.45 |
| duration=5, generate_audio_switch=false, resolution="1080p" | 0.75 |
| duration=5, generate_audio_switch=true, resolution="360p" | 0.8 |
| duration=5, generate_audio_switch=true, resolution="540p" | 0.8 |
| duration=5, generate_audio_switch=true, resolution="720p" | 0.9 |
| duration=5, generate_audio_switch=true, resolution="1080p" | 1.5 |
| duration=8, generate_audio_switch=false, resolution="360p" | 0.7 |
| duration=8, generate_audio_switch=false, resolution="540p" | 0.7 |
| duration=8, generate_audio_switch=false, resolution="720p" | 0.9 |
| duration=8, generate_audio_switch=false, resolution="1080p" | 1.5 |
| duration=8, generate_audio_switch=true, resolution="360p" | 1.15 |
| duration=8, generate_audio_switch=true, resolution="540p" | 1.15 |
| duration=8, generate_audio_switch=true, resolution="720p" | 1.35 |
| duration=8, generate_audio_switch=true, resolution="1080p" | 2.25 |
| duration=10, generate_audio_switch=false, resolution="360p" | 0.77 |
| duration=10, generate_audio_switch=false, resolution="540p" | 0.77 |
| duration=10, generate_audio_switch=false, resolution="720p" | 0.99 |
| duration=10, generate_audio_switch=false, resolution="1080p" | 1.65 |
| duration=10, generate_audio_switch=true, resolution="360p" | 1.22 |
| duration=10, generate_audio_switch=true, resolution="540p" | 1.22 |
| duration=10, generate_audio_switch=true, resolution="720p" | 1.44 |
| duration=10, generate_audio_switch=true, resolution="1080p" | 2.4 |

Formula: `((params.duration ?? 5) == 8 ? 2 : (params.duration ?? 5) == 10 ? 2.2 : 1) * ((params.resolution ?? "720p") == "1080p" ? 0.75 : (params.resolution ?? "720p") == "720p" ? 0.45 : 0.35) + ((params.generate_audio_switch ?? false) ? ((params.resolution ?? "720p") == "1080p" ? 0.75 : 0.45) : 0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v5.6/transition", "aspect_ratio": "16:9", "end_image": "https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/af999e05-fa52-446f-918f-58aa1b64b8ef.jpg", "first_image": "https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/55a29f2d-d2a4-4e84-bd9a-ccaca65d927e.jpg", "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v5.6/transition', {'aspect_ratio': '16:9', 'end_image': 'https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/af999e05-fa52-446f-918f-58aa1b64b8ef.jpg', 'first_image': 'https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/55a29f2d-d2a4-4e84-bd9a-ccaca65d927e.jpg', 'prompt': 'The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v5.6/transition", {
  "aspect_ratio": "16:9",
  "end_image": "https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/af999e05-fa52-446f-918f-58aa1b64b8ef.jpg",
  "first_image": "https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/55a29f2d-d2a4-4e84-bd9a-ccaca65d927e.jpg",
  "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v5.6/transition", sandbase.Params{
	"aspect_ratio": "16:9",
	"end_image": "https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/af999e05-fa52-446f-918f-58aa1b64b8ef.jpg",
	"first_image": "https://static.sandbase.ai/examples/5a1ac8c7-a67e-462b-b07a-27a7fa87cc66/input/55a29f2d-d2a4-4e84-bd9a-ccaca65d927e.jpg",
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
| `duration` | integer |  | The duration of the generated video in seconds. 1080p videos are limited to 5 or 8 seconds one of: `5`, `8`, `10`; default `5` |
| `end_image` | string | yes | URL of the image to use as the last frame  |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `first_image` | string | yes | URL of the image to use as the first frame  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue) default `false` |

## Details

PixVerse V5.6 transition generates a 5, 8 or 10 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p, with optional generated audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `first_image` | image URL, required | — | Start frame image URL. |
| `end_image` | image URL, required | — | End frame image URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` / `10` | 5 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration, plus an add-on when audio is on:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.35 | $0.35 | $0.45 | $0.75 |
| 8s | $0.70 | $0.70 | $0.90 | $1.50 |
| 10s | $0.77 | $0.77 | $0.99 | — |
| 5s with audio | $0.80 | $0.80 | $0.90 | $1.50 |
1080p supports up to 8 seconds.
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: `pixverse/v5.6/image-to-video`, `pixverse/v5.6/text-to-video`, `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v5.6/transition.json`](../../../../catalog/models/pixverse/v5.6/transition.json) · Store page: https://www.sandbase.ai/model/pixverse/v5.6/transition
