# PixVerse V7 Image to Video API: pricing, parameters and code examples

`pixverse/v7/image-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.10656 to $15.984 per run, depending on parameters · **Modes:** async

PixVerse V7 image-to-video animates a first-frame image into a 3 to 60 second clip guided by a text prompt at 480p, 720p, 1080p, or 2K and optional generated audio at no extra charge.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="480p" | 0.10656 |
| duration=3, resolution="720p" | 0.21312 |
| duration=3, resolution="1080p" | 0.42624 |
| duration=3, resolution="2k" | 0.7992 |
| duration=5, resolution="480p" | 0.1776 |
| duration=5, resolution="720p" | 0.3552 |
| duration=5, resolution="1080p" | 0.7104 |
| duration=5, resolution="2k" | 1.332 |
| duration=60, resolution="480p" | 2.1312 |
| duration=60, resolution="720p" | 4.2624 |
| duration=60, resolution="1080p" | 8.5248 |
| duration=60, resolution="2k" | 15.984 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "720p") == "2k" ? 0.2664 : (params.resolution ?? "720p") == "1080p" ? 0.14208 : (params.resolution ?? "720p") == "720p" ? 0.07104 : 0.03552)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v7/image-to-video", "image": "https://static.sandbase.ai/examples/2fc6eb01-bc8e-4df1-b807-bf2cf66f84ce/input/5c81bd9c-13df-4371-bcee-68bc70066704.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v7/image-to-video', {'image': 'https://static.sandbase.ai/examples/2fc6eb01-bc8e-4df1-b807-bf2cf66f84ce/input/5c81bd9c-13df-4371-bcee-68bc70066704.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v7/image-to-video", {
  "image": "https://static.sandbase.ai/examples/2fc6eb01-bc8e-4df1-b807-bf2cf66f84ce/input/5c81bd9c-13df-4371-bcee-68bc70066704.png",
  "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v7/image-to-video", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/2fc6eb01-bc8e-4df1-b807-bf2cf66f84ce/input/5c81bd9c-13df-4371-bcee-68bc70066704.png",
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
| `prompt` | string | yes | Prompt  |
| `duration` | integer |  | The duration of the generated video in seconds. v6 supports values from 1 to 15 seconds default `5`; range 3–60 |
| `resolution` | string |  | The resolution of the generated video one of: `480p`, `720p`, `1080p`, `2k`; default `"720p"` |
| `generate_audio_switch` | boolean |  | Generate dialogue, effects and ambience with the video. No extra charge. default `false` |

## Details

PixVerse V7 image-to-video animates a first-frame image into a 3 to 60 second clip guided by a text prompt at 480p, 720p, 1080p, or 2K and optional generated audio at no extra charge.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `480p` / `720p` / `1080p` / `2k` | `720p` | Sets the price tier. |
| `duration` | integer 3–60 | 5 | Output length in seconds. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per output second; the rate depends on resolution:
| Output | 480p | 720p | 1080p | 2k |
|---|---|---|---|---|
| 5s (default) | $0.1776 | $0.3552 | $0.7104 | $1.332 |
| 10s | $0.3552 | $0.7104 | $1.4208 | $2.664 |
Generated audio is included at no extra charge. Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: `pixverse/v7/text-to-video`, `pixverse/v6/max/image-to-video`, `pixverse/v6/image-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v7/image-to-video.json`](../../../../catalog/models/pixverse/v7/image-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v7/image-to-video
