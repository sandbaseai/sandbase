# Veo 3.1 Reference to Video API: pricing, parameters and code examples

`google/veo3.1/reference-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $1.6 to $4.8 per run, depending on parameters · **Modes:** async

Veo 3.1 Reference to Video by Google generates an 8 second clip from a text prompt and up to 3 reference images that keep a character, product, or style consistent, at 720p, 1080p, or 4K with optional audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=8, generate_audio=false, resolution="720p" | 1.6 |
| duration=8, generate_audio=false, resolution="1080p" | 1.6 |
| duration=8, generate_audio=false, resolution="4k" | 3.2 |
| duration=8, generate_audio=true, resolution="720p" | 3.2 |
| duration=8, generate_audio=true, resolution="1080p" | 3.2 |
| duration=8, generate_audio=true, resolution="4k" | 4.8 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "720p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "1080p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "4k" ? ((params.generate_audio ?? true) ? 0.60 : 0.40) : (0 / 0))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/veo3.1/reference-to-video", "aspect_ratio": "9:16", "duration": 8, "generate_audio": true, "images": ["https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/092e3a32-8d93-4c83-a906-f3ea1b3cfc23.jpg", "https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/9ab4b0a2-4eb4-43c0-a43d-a0371ab90ca7.jpg"], "prompt": "Image 1 is the climber, Image 2 is the wall. He jams his hands into the final crack, pulls over the top edge and lets out a shout of joy as the camera tilts down to the valley far below. Rope rustling, carabiners clinking, wind.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/veo3.1/reference-to-video', {'aspect_ratio': '9:16', 'duration': 8, 'generate_audio': True, 'images': ['https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/092e3a32-8d93-4c83-a906-f3ea1b3cfc23.jpg', 'https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/9ab4b0a2-4eb4-43c0-a43d-a0371ab90ca7.jpg'], 'prompt': 'Image 1 is the climber, Image 2 is the wall. He jams his hands into the final crack, pulls over the top edge and lets out a shout of joy as the camera tilts down to the valley far below. Rope rustling, carabiners clinking, wind.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/veo3.1/reference-to-video", {
  "aspect_ratio": "9:16",
  "duration": 8,
  "generate_audio": true,
  "images": [
    "https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/092e3a32-8d93-4c83-a906-f3ea1b3cfc23.jpg",
    "https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/9ab4b0a2-4eb4-43c0-a43d-a0371ab90ca7.jpg"
  ],
  "prompt": "Image 1 is the climber, Image 2 is the wall. He jams his hands into the final crack, pulls over the top edge and lets out a shout of joy as the camera tilts down to the valley far below. Rope rustling, carabiners clinking, wind.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/veo3.1/reference-to-video", sandbase.Params{
	"aspect_ratio": "9:16",
	"duration": 8,
	"generate_audio": true,
	"images": []any{"https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/092e3a32-8d93-4c83-a906-f3ea1b3cfc23.jpg", "https://static.sandbase.ai/examples/4dbcbbb0-729b-4547-9d24-4deeb79f5241/input/9ab4b0a2-4eb4-43c0-a43d-a0371ab90ca7.jpg"},
	"prompt": "Image 1 is the climber, Image 2 is the wall. He jams his hands into the final crack, pulls over the top edge and lets out a shout of joy as the camera tilts down to the valley far below. Rope rustling, carabiners clinking, wind.",
	"resolution": "720p",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for more reproducible results. range 0–4294967295 |
| `images` | array | yes | Up to 3 reference images of subjects to keep consistent in the video.  |
| `prompt` | string | yes | The text prompt describing the video you want to generate  |
| `duration` | integer |  | Reference-to-video only supports 8 seconds. one of: `8`; default `8` |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `16:9`, `9:16`; default `"16:9"` |
| `generate_audio` | boolean |  | Generate synchronized audio. Videos without audio are cheaper. default `true` |

## Details

Veo 3.1 reference-to-video: up to 3 reference images keep a character, product, or style consistent in a new 8 second clip with native audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `images` | image URL[] (≤3), required | — | Up to 3 reference images, Image 1 to Image 3. |
| `duration` | 8 | 8 | Output length in seconds. |
| `resolution` | `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects; turning it off lowers the rate. |
| `seed` | integer 0–4294967295 | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds, Google's list price. With audio: $0.40 at 720p, $0.40 at 1080p, $0.60 at 4k. Without audio: $0.20 / $0.20 / $0.40 respectively.

| Output | 720p | 1080p | 4k |
|---|---|---|---|
| 8s with audio (default) | $3.20 | $3.20 | $4.80 |
| 8s without audio | $1.60 | $1.60 | $3.20 |

Failed runs are not charged.

### Prompting

- Say what each reference is: “Image 1 is the host, Image 2 is the studio”.
- Describe the action and the sound; the references set appearance.

### Limits

- Up to 3 reference images; clips are 8 seconds.
- Use Veo 3.1 Fast for cheaper drafts.

### Also on SandBase

Other Veo 3.1 endpoints: `google/veo3.1/text-to-video`, `google/veo3.1/image-to-video`, `google/veo3.1/first-last-frame-to-video`, `google/veo3.1/video-extend`, `google/veo3.1/fast/text-to-video`, `google/veo3.1/lite/text-to-video`.

---
Machine-readable: [`catalog/models/google/veo3.1/reference-to-video.json`](../../../../catalog/models/google/veo3.1/reference-to-video.json) · Store page: https://www.sandbase.ai/model/google/veo3.1/reference-to-video
