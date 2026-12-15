# PixVerse V4.5 Text to Video API: pricing, parameters and code examples

`pixverse/v4.5/text-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.25 to $1.4 per run, depending on parameters · **Modes:** async

PixVerse V4.5 text-to-video generates a 5 or 8 second clip from a text prompt at 360p to 1080p, with aspect ratio and style presets.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.25 |
| duration=5, resolution="540p" | 0.25 |
| duration=5, resolution="720p" | 0.35 |
| duration=5, resolution="1080p" | 0.7 |
| duration=8, resolution="360p" | 0.5 |
| duration=8, resolution="540p" | 0.5 |
| duration=8, resolution="720p" | 0.7 |
| duration=8, resolution="1080p" | 1.4 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.70 : (params.resolution ?? "720p") == "720p" ? 0.35 : 0.25) * ((params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v4.5/text-to-video", "prompt": "Epic low-cut camera capture of a girl clad in ultraviolet threads, Peter Max art style depiction, luminous diamond skin glistening under a vast moon'\''s radiance, embodied in a superhuman flight among mystical ruins, symbolizing a deity'\''s ritual ascent, hyper-detailed"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v4.5/text-to-video', {'prompt': "Epic low-cut camera capture of a girl clad in ultraviolet threads, Peter Max art style depiction, luminous diamond skin glistening under a vast moon's radiance, embodied in a superhuman flight among mystical ruins, symbolizing a deity's ritual ascent, hyper-detailed"})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v4.5/text-to-video", {
  "prompt": "Epic low-cut camera capture of a girl clad in ultraviolet threads, Peter Max art style depiction, luminous diamond skin glistening under a vast moon's radiance, embodied in a superhuman flight among mystical ruins, symbolizing a deity's ritual ascent, hyper-detailed"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v4.5/text-to-video", sandbase.Params{
	"prompt": "Epic low-cut camera capture of a girl clad in ultraviolet threads, Peter Max art style depiction, luminous diamond skin glistening under a vast moon's radiance, embodied in a superhuman flight among mystical ruins, symbolizing a deity's ritual ascent, hyper-detailed",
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
| `prompt` | string | yes | Prompt  |
| `duration` | integer |  | The duration of the generated video in seconds. 8s videos cost double. 1080p videos are limited to 5 seconds one of: `5`, `8`; default `5` |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |

## Details

PixVerse V4.5 text-to-video generates a 5 or 8 second clip from a text prompt at 360p to 1080p, with aspect ratio and style presets.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` | 5 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.25 | $0.25 | $0.35 | $0.70 |
| 8s | $0.50 | $0.50 | $0.70 | $1.40 |
Failed runs are not charged.
### Prompting
- Describe subject, action, setting and camera in one or two sentences.
### Also on SandBase
Related: `pixverse/v4.5/effects`, `pixverse/v4.5/image-to-video`, `pixverse/v4.5/image-to-video/fast`, `pixverse/v4.5/text-to-video/fast`, `pixverse/v6/image-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v4.5/text-to-video.json`](../../../../catalog/models/pixverse/v4.5/text-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v4.5/text-to-video
