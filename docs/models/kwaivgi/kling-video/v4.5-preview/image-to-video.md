# Kling 4.5 Preview Image to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v4.5-preview/image-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.147 to $8.865 per run, depending on parameters · **Modes:** async

Kling 4.5 Preview Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-45 second video at 480p or 1080p. It is an early-access preview of Kling 4.5 with stronger motion, camera control and prompt adherence than Kling 4.0.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="480p" | 0.147 |
| duration=3, resolution="1080p" | 0.591 |
| duration=10, resolution="480p" | 0.49 |
| duration=10, resolution="1080p" | 1.97 |
| duration=45, resolution="480p" | 2.205 |
| duration=45, resolution="1080p" | 8.865 |

Formula: `(params.duration ?? 10) * ((params.resolution ?? "1080p") == "480p" ? 0.049 : 0.197)`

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
| `duration` | integer |  | Output length in seconds (3-45). default `10`; range 3–45 |
| `end_image` | string |  | Optional last frame, as an image file or URL.  |
| `resolution` | string |  | Output resolution. 480p is the lower-cost draft tier; a 480p result can be finished at 1080p with kwaivgi/kling-video/v4.5-preview/draft-to-video. one of: `480p`, `1080p`; default `"1080p"` |

## Details

Animate a first frame and optionally guide the ending with a last frame. Generate 3–45 seconds of video at 480p or 1080p.

### Fields

| Field | Type | SandBase default | Description |
|---|---|---|---|
| `prompt` | String, required | — | Describe what to include and what to avoid. Up to 52,000 English characters or 22,000 non-English characters. See below for mixed input. |
| `image` | Image file or URL, required | — | First frame. |
| `end_image` | Image file or URL, optional | — | Last frame. Requires a first frame. |
| `resolution` | String, optional | `1080p` | Choose `480p` for a draft or `1080p` for full resolution. |
| `duration` | Integer, optional | `10` | Length in seconds, from 3 to 45. This field takes precedence over any duration in the prompt. |

### Prompt length

The limit depends on the characters in your prompt.

- English only — up to 52,000 characters.
- Non-English only — up to 22,000 characters.
- Mixed input — let `E` count English characters and `N` count non-English characters. The full prompt must satisfy `E / 52000 + N / 22000 ≤ 1`.

For example, 26,000 English characters and 11,000 non-English characters together use the full allowance.

**Example prompt**

> The camera slowly moves closer as the mist lifts from the lake. Keep the horizon steady and avoid sudden cuts.

### Image requirements

Provide one first frame and optionally one last frame. Each image must be a JPG, JPEG or PNG file up to 30 MB. Width and height must each be at least 300 pixels. The width-to-height ratio must be between 2:5 and 5:2. The exact output dimensions can vary with the input image.

### Draft mode

Generate a `480p` draft. Within 14 days of successful generation, pass `outputs[0].draft_id` as `draft_id` to `kwaivgi/kling-video/v4.5-preview/draft-to-video` to render a 1080p version with the same duration and aspect ratio. The 1080p render is billed separately.

### Billing

Billed per output second: $0.049 at 480p (draft tier), $0.197 at 1080p.

| Output | Price |
|---|---|
| 10s, 1080p (default) | $1.97 |
| 10s, 480p | $0.49 |
| 5s, 1080p | $0.985 |
| 45s, 1080p | $8.865 |

Failed runs are not charged.

### Also on SandBase

Kling 4.5 Preview: `kwaivgi/kling-video/v4.5-preview/text-to-video`, `kwaivgi/kling-video/v4.5-preview/image-to-video`, `kwaivgi/kling-video/v4.5-preview/draft-to-video`. Kling 4.0: `kwaivgi/kling-video/v4/text-to-video`, `kwaivgi/kling-video/v4/image-to-video`, `kwaivgi/kling-video/v4/reference-to-video`, `kwaivgi/kling-video/v4/video-edit`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v4.5-preview/image-to-video.json`](../../../../../catalog/models/kwaivgi/kling-video/v4.5-preview/image-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v4.5-preview/image-to-video
