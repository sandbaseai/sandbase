# PixVerse V4.5 Image to Video Fast API: pricing, parameters and code examples

`pixverse/v4.5/image-to-video/fast` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.5 to $0.7 per run, depending on parameters · **Modes:** async

PixVerse V4.5 image-to-video animates a first-frame image into a 5 second clip from a text prompt at 360p to 720p, with style presets. Fast tier: quicker turnaround at a higher price.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="360p" | 0.5 |
| resolution="540p" | 0.5 |
| resolution="720p" | 0.7 |

Formula: `(params.resolution ?? "720p") == "720p" ? 0.70 : 0.50`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v4.5/image-to-video/fast", "image": "https://static.sandbase.ai/examples/1cd186ef-6313-42c7-aaba-02cfec3d5dd0/input/af7c46f4-8617-4e76-a774-bc9b3d0cd4dc.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v4.5/image-to-video/fast', {'image': 'https://static.sandbase.ai/examples/1cd186ef-6313-42c7-aaba-02cfec3d5dd0/input/af7c46f4-8617-4e76-a774-bc9b3d0cd4dc.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v4.5/image-to-video/fast", {
  "image": "https://static.sandbase.ai/examples/1cd186ef-6313-42c7-aaba-02cfec3d5dd0/input/af7c46f4-8617-4e76-a774-bc9b3d0cd4dc.png",
  "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v4.5/image-to-video/fast", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/1cd186ef-6313-42c7-aaba-02cfec3d5dd0/input/af7c46f4-8617-4e76-a774-bc9b3d0cd4dc.png",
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
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`; default `"720p"` |

## Details

PixVerse V4.5 image-to-video animates a first-frame image into a 5 second clip from a text prompt at 360p to 720p, with style presets. Fast tier: quicker turnaround at a higher price.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `360p` / `540p` / `720p` | `720p` | Sets the price tier. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per 5-second clip; the price depends on resolution:
| Output | 360p | 540p | 720p |
|---|---|---|---|
| 5s (default) | $0.50 | $0.50 | $0.70 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: `pixverse/v4.5/effects`, `pixverse/v4.5/image-to-video`, `pixverse/v4.5/text-to-video`, `pixverse/v4.5/text-to-video/fast`, `pixverse/v6/image-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v4.5/image-to-video/fast.json`](../../../../../catalog/models/pixverse/v4.5/image-to-video/fast.json) · Store page: https://www.sandbase.ai/model/pixverse/v4.5/image-to-video/fast
