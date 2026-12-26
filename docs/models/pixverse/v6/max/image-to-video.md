# PixVerse V6 Max Image to Video API: pricing, parameters and code examples

`pixverse/v6/max/image-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.054 to $3.78 per run, depending on parameters · **Modes:** async

PixVerse V6 Max image-to-video animates a first-frame image into a 1 to 15 second clip from a text prompt at 360p to 1080p, with style presets and optional generated audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio_switch`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, generate_audio_switch=false, resolution="360p" | 0.054 |
| duration=1, generate_audio_switch=false, resolution="540p" | 0.081 |
| duration=1, generate_audio_switch=false, resolution="720p" | 0.099 |
| duration=1, generate_audio_switch=false, resolution="1080p" | 0.198 |
| duration=1, generate_audio_switch=true, resolution="360p" | 0.081 |
| duration=1, generate_audio_switch=true, resolution="540p" | 0.099 |
| duration=1, generate_audio_switch=true, resolution="720p" | 0.135 |
| duration=1, generate_audio_switch=true, resolution="1080p" | 0.252 |
| duration=5, generate_audio_switch=false, resolution="360p" | 0.27 |
| duration=5, generate_audio_switch=false, resolution="540p" | 0.405 |
| duration=5, generate_audio_switch=false, resolution="720p" | 0.495 |
| duration=5, generate_audio_switch=false, resolution="1080p" | 0.99 |
| duration=5, generate_audio_switch=true, resolution="360p" | 0.405 |
| duration=5, generate_audio_switch=true, resolution="540p" | 0.495 |
| duration=5, generate_audio_switch=true, resolution="720p" | 0.675 |
| duration=5, generate_audio_switch=true, resolution="1080p" | 1.26 |
| duration=15, generate_audio_switch=false, resolution="360p" | 0.81 |
| duration=15, generate_audio_switch=false, resolution="540p" | 1.215 |
| duration=15, generate_audio_switch=false, resolution="720p" | 1.485 |
| duration=15, generate_audio_switch=false, resolution="1080p" | 2.97 |
| duration=15, generate_audio_switch=true, resolution="360p" | 1.215 |
| duration=15, generate_audio_switch=true, resolution="540p" | 1.485 |
| duration=15, generate_audio_switch=true, resolution="720p" | 2.025 |
| duration=15, generate_audio_switch=true, resolution="1080p" | 3.78 |

Formula: `(params.duration ?? 5) * ((params.generate_audio_switch ?? false) ? ((params.resolution ?? "720p") == "1080p" ? 0.252 : (params.resolution ?? "720p") == "720p" ? 0.135 : (params.resolution ?? "720p") == "540p" ? 0.099 : 0.081) : ((params.resolution ?? "720p") == "1080p" ? 0.198 : (params.resolution ?? "720p") == "720p" ? 0.099 : (params.resolution ?? "720p") == "540p" ? 0.081 : 0.054))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v6/max/image-to-video", "image": "https://static.sandbase.ai/examples/443dbc25-7fff-4563-a859-d1eddf42e3d7/input/10177ffd-f477-44d7-a218-80367facd725.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v6/max/image-to-video', {'image': 'https://static.sandbase.ai/examples/443dbc25-7fff-4563-a859-d1eddf42e3d7/input/10177ffd-f477-44d7-a218-80367facd725.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v6/max/image-to-video", {
  "image": "https://static.sandbase.ai/examples/443dbc25-7fff-4563-a859-d1eddf42e3d7/input/10177ffd-f477-44d7-a218-80367facd725.png",
  "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v6/max/image-to-video", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/443dbc25-7fff-4563-a859-d1eddf42e3d7/input/10177ffd-f477-44d7-a218-80367facd725.png",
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
| `duration` | integer |  | The duration of the generated video in seconds. v6 supports values from 1 to 15 seconds default `5`; range 1–15 |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue) default `false` |
| `generate_multi_clip_switch` | boolean |  | Let the model cut between several shots inside one clip. default `false` |

## Details

PixVerse V6 Max image-to-video animates a first-frame image into a 1 to 15 second clip from a text prompt at 360p to 1080p, with style presets and optional generated audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | integer 1–15 | 5 | Output length in seconds. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `generate_multi_clip_switch` | boolean | false | Cut between several shots in one clip. No extra charge. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per output second; the rate depends on resolution and whether audio is on:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.27 | $0.405 | $0.495 | $0.99 |
| 10s | $0.54 | $0.81 | $0.99 | $1.98 |
| 5s with audio | $0.405 | $0.495 | $0.675 | $1.26 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: `pixverse/v6/extend`, `pixverse/v6/image-to-video`, `pixverse/v6/max/text-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v6/max/image-to-video.json`](../../../../../catalog/models/pixverse/v6/max/image-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v6/max/image-to-video
