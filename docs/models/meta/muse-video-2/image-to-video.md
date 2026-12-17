# Meta Muse Video 2 Image to Video API: pricing, parameters and code examples

`meta/muse-video-2/image-to-video` · video generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.32 to $2.4 per run, depending on parameters · **Modes:** async

Animate an image into a 4-30 second 720p video with synchronized native audio using Meta Muse Video 2.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=4 | 0.32 |
| duration=5 | 0.4 |
| duration=30 | 2.4 |

Formula: `(params.duration ?? 5) * 0.08`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/muse-video-2/image-to-video", "aspect_ratio": "16:9", "image": "https://static.sandbase.ai/examples/3adaab9a-55c5-4734-9158-7dbae249f26d/input/281ed0a6-2522-4ae8-84e7-a212f9d2b165.webp", "prompt": "The person in the painting slowly turns their head and smiles"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/muse-video-2/image-to-video', {'aspect_ratio': '16:9', 'image': 'https://static.sandbase.ai/examples/3adaab9a-55c5-4734-9158-7dbae249f26d/input/281ed0a6-2522-4ae8-84e7-a212f9d2b165.webp', 'prompt': 'The person in the painting slowly turns their head and smiles'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/muse-video-2/image-to-video", {
  "aspect_ratio": "16:9",
  "image": "https://static.sandbase.ai/examples/3adaab9a-55c5-4734-9158-7dbae249f26d/input/281ed0a6-2522-4ae8-84e7-a212f9d2b165.webp",
  "prompt": "The person in the painting slowly turns their head and smiles"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/muse-video-2/image-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"image": "https://static.sandbase.ai/examples/3adaab9a-55c5-4734-9158-7dbae249f26d/input/281ed0a6-2522-4ae8-84e7-a212f9d2b165.webp",
	"prompt": "The person in the painting slowly turns their head and smiles",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Image used as the first frame of the video.  |
| `prompt` | string | yes | Text prompt describing the motion, sound, and camera movement.  |
| `duration` | integer |  | Length of the generated video in seconds (4-30). default `5`; range 4–30 |
| `resolution` | string |  | Resolution of the generated video. one of: `720p`; default `"720p"` |
| `aspect_ratio` | string |  | Aspect ratio of the generated video. Omit to use the supported ratio closest to the input. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |

## Details

Meta Muse Video 2 animates an image (used as the first frame) into a 4-30 second 720p clip with synchronized native audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the motion, sound, and camera. |
| `image` | image URL, required | — | First frame of the video. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | — | Omit to use the ratio closest to the image. |
| `duration` | integer 4–30 | 5 | Output length in seconds. |
| `resolution` | `720p` | `720p` | Only 720p is available. |
### Billing
$0.08 per second of generated video. Audio is included.
| Output | Price |
|---|---:|
| 5s (default) | $0.40 |
| 10s | $0.80 |
| 30s | $2.40 |
Failed runs are not charged.
### Also on SandBase
Other Muse Video 2 endpoints: `meta/muse-video-2/text-to-video`, `meta/muse-video-2/reference-to-video`, `meta/muse-video-2/continue-video`, `meta/muse-video-2/video-to-video`.

---
Machine-readable: [`catalog/models/meta/muse-video-2/image-to-video.json`](../../../../catalog/models/meta/muse-video-2/image-to-video.json) · Store page: https://www.sandbase.ai/model/meta/muse-video-2/image-to-video
