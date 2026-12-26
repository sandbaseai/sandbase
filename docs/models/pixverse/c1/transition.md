# PixVerse C1 Transition API: pricing, parameters and code examples

`pixverse/c1/transition` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 to $6 per run, depending on parameters · **Modes:** async

PixVerse C1 transition generates a 1 to 15 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p, with optional generated audio.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, resolution="360p" | 0.1 |
| duration=1, resolution="540p" | 0.1 |
| duration=1, resolution="720p" | 0.2 |
| duration=1, resolution="1080p" | 0.4 |
| duration=5, resolution="360p" | 0.5 |
| duration=5, resolution="540p" | 0.5 |
| duration=5, resolution="720p" | 1 |
| duration=5, resolution="1080p" | 2 |
| duration=15, resolution="360p" | 1.5 |
| duration=15, resolution="540p" | 1.5 |
| duration=15, resolution="720p" | 3 |
| duration=15, resolution="1080p" | 6 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "720p") == "1080p" ? 0.40 : (params.resolution ?? "720p") == "720p" ? 0.20 : 0.10)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/c1/transition", "aspect_ratio": "16:9", "end_image": "https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/5e785ab8-7e9d-4a0b-9adb-0bef0bf926c3.jpg", "first_image": "https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/d13f7119-6e91-46f6-98a1-3a2a476db48e.jpg", "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/c1/transition', {'aspect_ratio': '16:9', 'end_image': 'https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/5e785ab8-7e9d-4a0b-9adb-0bef0bf926c3.jpg', 'first_image': 'https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/d13f7119-6e91-46f6-98a1-3a2a476db48e.jpg', 'prompt': 'The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/c1/transition", {
  "aspect_ratio": "16:9",
  "end_image": "https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/5e785ab8-7e9d-4a0b-9adb-0bef0bf926c3.jpg",
  "first_image": "https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/d13f7119-6e91-46f6-98a1-3a2a476db48e.jpg",
  "prompt": "The camera dives below the calm sea surface and a cat swims toward the lens through the bubbles"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/c1/transition", sandbase.Params{
	"aspect_ratio": "16:9",
	"end_image": "https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/5e785ab8-7e9d-4a0b-9adb-0bef0bf926c3.jpg",
	"first_image": "https://static.sandbase.ai/examples/f0eb5a8c-d79e-4de6-8480-3a734e5302fa/input/d13f7119-6e91-46f6-98a1-3a2a476db48e.jpg",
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
| `prompt` | string | yes | The prompt for the transition  |
| `duration` | integer |  | The duration of the generated video in seconds (1-15) default `5`; range 1–15 |
| `end_image` | string | yes | URL of the image to use as the last frame  |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `first_image` | string | yes | URL of the image to use as the first frame  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `1:1`, `3:4`, `2:3`, `9:16`; default `"16:9"` |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue) default `false` |

## Details

PixVerse C1 transition generates a 1 to 15 second clip that moves from a first-frame image to an end-frame image, guided by a text prompt, at 360p to 1080p, with optional generated audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `first_image` | image URL, required | — | Start frame image URL. |
| `end_image` | image URL, required | — | End frame image URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | integer 1–15 | 5 | Output length in seconds. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `1:1` / `3:4` / `2:3` / `9:16` | `16:9` | Output frame shape. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per output second; the rate depends on resolution:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.50 | $0.50 | $1.00 | $2.00 |
| 10s | $1.00 | $1.00 | $2.00 | $4.00 |
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: `pixverse/c1/image-to-video`, `pixverse/c1/reference-to-video`, `pixverse/c1/text-to-video`, `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/c1/transition.json`](../../../../catalog/models/pixverse/c1/transition.json) · Store page: https://www.sandbase.ai/model/pixverse/c1/transition
