# Vidu Q2 Image to Video Turbo API: pricing, parameters and code examples

`vidu/q2/image-to-video/turbo` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 to $0.55 per run, depending on parameters · **Modes:** async

Vidu Q2 Turbo image-to-video is the faster, lower-cost Q2 tier: animate a first-frame image, optionally toward an end frame, into a 2 to 8 second clip at 720p or 1080p.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=2, resolution="720p" | 0.1 |
| duration=2, resolution="1080p" | 0.3 |
| duration=3, resolution="720p" | 0.15 |
| duration=3, resolution="1080p" | 0.35 |
| duration=4, resolution="720p" | 0.2 |
| duration=4, resolution="1080p" | 0.4 |
| duration=5, resolution="720p" | 0.25 |
| duration=5, resolution="1080p" | 0.45 |
| duration=6, resolution="720p" | 0.3 |
| duration=6, resolution="1080p" | 0.5 |
| duration=7, resolution="720p" | 0.35 |
| duration=7, resolution="1080p" | 0.55 |

Formula: `(params.resolution ?? "720p") == "1080p" ? 0.20 + (params.duration ?? 4) * 0.05 : (params.duration ?? 4) * 0.05`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q2/image-to-video/turbo", "prompt": "A woman walking through a vibrant city street at night, neon lights reflecting off wet pavement.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/q2/image-to-video/turbo/input_image_0.webp"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q2/image-to-video/turbo', {'prompt': 'A woman walking through a vibrant city street at night, neon lights reflecting off wet pavement.', 'image': 'https://static.sandbase.ai/examples/shengshu/vidu/q2/image-to-video/turbo/input_image_0.webp'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/q2/image-to-video/turbo", {
  "prompt": "A woman walking through a vibrant city street at night, neon lights reflecting off wet pavement.",
  "image": "https://static.sandbase.ai/examples/shengshu/vidu/q2/image-to-video/turbo/input_image_0.webp"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/q2/image-to-video/turbo", sandbase.Params{
	"prompt": "A woman walking through a vibrant city street at night, neon lights reflecting off wet pavement.",
	"image": "https://static.sandbase.ai/examples/shengshu/vidu/q2/image-to-video/turbo/input_image_0.webp",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bgm` | boolean |  | Whether to add background music to the video (only for 4-second videos) default `false` |
| `seed` | integer |  | Random seed for reproducibility. If None, a random seed is chosen.  |
| `image` | string | yes | URL of the image to use as the starting frame  |
| `prompt` | string | yes | Text prompt for video generation, max 3000 characters  |
| `duration` | integer |  | Duration of the video in seconds one of: `2`, `3`, `4`, `5`, `6`, `7`, `8`; default `4` |
| `end_image` | string |  | URL of the image to use as the ending frame. When provided, generates a transition video between start and end frames.  |
| `resolution` | string |  | Output video resolution one of: `720p`, `1080p`; default `"720p"` |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu Q2 Turbo image-to-video is the faster, lower-cost Q2 tier: animate a first-frame image, optionally toward an end frame, into a 2 to 8 second clip at 720p or 1080p.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `end_image` | image URL | — | End frame image URL. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `2` / `3` / `4` / `5` / `6` / `7` / `8` | 4 | Output length in seconds. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `bgm` | boolean | false | Add background music. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Duration | 720p | 1080p |
|---|---|---|
| 2s | $0.10 | $0.30 |
| 4s (default) | $0.20 | $0.40 |
| 8s | $0.40 | $0.60 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: `vidu/q2/image-to-video/pro`, `vidu/q2/reference-to-image`, `vidu/q2/reference-to-video/pro`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/q2/image-to-video/turbo.json`](../../../../../catalog/models/vidu/q2/image-to-video/turbo.json) · Store page: https://www.sandbase.ai/model/vidu/q2/image-to-video/turbo
