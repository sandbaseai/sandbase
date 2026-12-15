# Kling 4.5 Preview Image to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v4.5-preview/image-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.471 to $12.69 per run, depending on parameters · **Modes:** async

Kling 4.5 Preview Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-45 second video at 480p or 1080p. It is an early-access preview of Kling 4.5 with stronger motion, camera control and prompt adherence than Kling 4.0.

## Pricing

- Depends on parameters (`params.duration`, `params.dynamic_range`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, dynamic_range="sdr", resolution="480p" | 0.471 |
| duration=3, dynamic_range="sdr", resolution="1080p" | 0.705 |
| duration=3, dynamic_range="hdr", resolution="480p" | 0.471 |
| duration=3, dynamic_range="hdr", resolution="1080p" | 0.846 |
| duration=5, dynamic_range="sdr", resolution="480p" | 0.785 |
| duration=5, dynamic_range="sdr", resolution="1080p" | 1.175 |
| duration=5, dynamic_range="hdr", resolution="480p" | 0.785 |
| duration=5, dynamic_range="hdr", resolution="1080p" | 1.41 |
| duration=45, dynamic_range="sdr", resolution="480p" | 7.065 |
| duration=45, dynamic_range="sdr", resolution="1080p" | 10.575 |
| duration=45, dynamic_range="hdr", resolution="480p" | 7.065 |
| duration=45, dynamic_range="hdr", resolution="1080p" | 12.69 |

Formula: `(params.duration ?? 5) * (((params.resolution ?? "1080p") == "480p" ? 0.157 : 0.235) + ((params.dynamic_range ?? "sdr") == "hdr" ? ((params.resolution ?? "1080p") == "1080p" ? 0.047 : 0.0) : 0.0))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v4.5-preview/image-to-video", "end_image": "https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8c8f164a-955c-43dd-8db1-9a4462d0b3eb.png", "image": "https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8da93304-2f1a-42d8-8bf6-27cca941af46.png", "prompt": "Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v4.5-preview/image-to-video', {'end_image': 'https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8c8f164a-955c-43dd-8db1-9a4462d0b3eb.png', 'image': 'https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8da93304-2f1a-42d8-8bf6-27cca941af46.png', 'prompt': 'Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kwaivgi/kling-video/v4.5-preview/image-to-video", {
  "end_image": "https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8c8f164a-955c-43dd-8db1-9a4462d0b3eb.png",
  "image": "https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8da93304-2f1a-42d8-8bf6-27cca941af46.png",
  "prompt": "Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kwaivgi/kling-video/v4.5-preview/image-to-video", sandbase.Params{
	"end_image": "https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8c8f164a-955c-43dd-8db1-9a4462d0b3eb.png",
	"image": "https://static.sandbase.ai/examples/433ffeb5-6a4c-46a6-85df-35ed5b509f42/input/8da93304-2f1a-42d8-8bf6-27cca941af46.png",
	"prompt": "Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | First frame, as an image file or URL. Min 300x300 px, aspect ratio 0.4-2.5, up to 30 MB.  |
| `prompt` | string | yes | Describe subject, action, camera and light.  |
| `duration` | integer |  | Output length in seconds (3-45). default `5`; range 3–45 |
| `end_image` | string |  | Optional last frame, as an image file or URL.  |
| `resolution` | string |  | Output resolution. one of: `480p`, `1080p`; default `"1080p"` |
| `dynamic_range` | string |  | hdr outputs 10-bit HDR video; 1080p and 4k only. one of: `sdr`, `hdr`; default `"sdr"` |

## Details

Kling 4.5 Preview image-to-video animates a start image, optionally toward an end image, into a 3–45 second clip at 480p or 1080p.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `image` | image file or URL, required | — | First frame. Min 300×300 px, aspect ratio 0.4–2.5, up to 30 MB. |
| `end_image` | image file or URL | — | Optional last frame. |
| `resolution` | `480p` / `1080p` | `1080p` | Output resolution. |
| `dynamic_range` | `sdr` / `hdr` | `sdr` | `hdr` outputs 10-bit HDR video. 1080p only. |
| `duration` | 3–45 | 5 | Output length in seconds. |
### Billing
Billed per output second: $0.157 at 480p, $0.235 at 1080p. HDR adds $0.047 per output second at 1080p.
| Output | Price |
|---|---|
| 5s, 1080p (default) | $1.175 |
| 5s, 480p | $0.785 |
| 5s, 1080p, HDR | $1.41 |
| 10s, 1080p | $2.35 |
| 45s, 1080p | $10.575 |
Failed runs are not charged.
### Prompting
- Describe what moves and how the camera moves; the image sets the look.
### Limits
- Kling 4.5 is in early access (preview). Output and availability may change when the final release ships.
- Clips are 3–45 seconds. Resolution is 480p or 1080p (no 720p or 4K).
### Also on SandBase
Kling 4.5 Preview: `kwaivgi/kling-video/v4.5-preview/text-to-video`, `kwaivgi/kling-video/v4.5-preview/image-to-video`. Kling 4.0: `kwaivgi/kling-video/v4/text-to-video`, `kwaivgi/kling-video/v4/image-to-video`, `kwaivgi/kling-video/v4/reference-to-video`, `kwaivgi/kling-video/v4/video-edit`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v4.5-preview/image-to-video.json`](../../../../../catalog/models/kwaivgi/kling-video/v4.5-preview/image-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v4.5-preview/image-to-video
