# PixVerse Swap API: pricing, parameters and code examples

`pixverse/swap` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $3.62 per call · **Modes:** async

PixVerse Swap replaces a person, object, or background in a video with the subject of a reference image, at 360p, 540p, or 720p, keeping the original motion and optionally the original sound.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `0.02 + ((params.resolution ?? "720p") == "720p" ? 0.12 : 0.09) * (usage.duration ?? media_duration(params.video) ?? 30.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/swap", "image": "https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/406b3244-cc89-44a7-a6a9-7a903f93c657.jpg", "swap_mode": "person", "video": "https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/4679cadc-d40d-45be-942d-14cb17bcbca1.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/swap', {'image': 'https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/406b3244-cc89-44a7-a6a9-7a903f93c657.jpg', 'swap_mode': 'person', 'video': 'https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/4679cadc-d40d-45be-942d-14cb17bcbca1.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/swap", {
  "image": "https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/406b3244-cc89-44a7-a6a9-7a903f93c657.jpg",
  "swap_mode": "person",
  "video": "https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/4679cadc-d40d-45be-942d-14cb17bcbca1.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/swap", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/406b3244-cc89-44a7-a6a9-7a903f93c657.jpg",
	"swap_mode": "person",
	"video": "https://static.sandbase.ai/examples/5387714e-1ac6-401c-8493-59bf0d61242a/input/4679cadc-d40d-45be-942d-14cb17bcbca1.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for generation  |
| `image` | string | yes | URL of the target image for swapping  |
| `video` | string | yes | URL of the external video to swap  |
| `swap_mode` | string |  | The swap mode to use one of: `person`, `object`, `background`; default `"person"` |
| `resolution` | string |  | The output resolution (1080p not supported) one of: `360p`, `540p`, `720p`; default `"720p"` |
| `keyframe_id` | integer |  | The keyframe ID to use for face/object mapping. The input video is normalized to 24 FPS before processing, so keyframe 1 = first frame, keyframe 24 = 1 second in, etc. Valid range: 1 to (duration_seconds * 24). default `1`; range 1– |
| `original_sound_switch` | boolean |  | Whether to keep the original audio default `true` |

## Details

PixVerse Swap replaces a person, object, or background in a video with the subject of a reference image, at 360p, 540p, or 720p, keeping the original motion and optionally the original sound.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Reference image with the new subject. |
| `video` | video URL, required | — | Input video URL. |
| `swap_mode` | `person` / `object` / `background` | `person` | What to replace: `person`, `object`, or `background`. |
| `resolution` | `360p` / `540p` / `720p` | `720p` | Sets the price tier. |
| `original_sound_switch` | boolean | true | Keep the input video's original audio. |
| `keyframe_id` | integer | 1 | Frame (1-based) used to locate the subject in the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay by input video length; the rate depends on resolution:
| Video length | 360p | 540p | 720p |
|---|---|---|---|
| 5s | $0.47 | $0.47 | $0.62 |
| 10s | $0.92 | $0.92 | $1.22 |
| 30s | $2.72 | $2.72 | $3.62 |
Failed runs are not charged.
### Prompting
- Pick a `keyframe_id` where the subject to replace is clearly visible.
- Use a reference image with the new subject on a plain background.
### Also on SandBase
Related: `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/swap.json`](../../../catalog/models/pixverse/swap.json) · Store page: https://www.sandbase.ai/model/pixverse/swap
