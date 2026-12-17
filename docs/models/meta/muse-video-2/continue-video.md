# Meta Muse Video 2 Continue Video API: pricing, parameters and code examples

`meta/muse-video-2/continue-video` · video generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $2.8 per call · **Modes:** async

Continue an existing clip with a new 4-30 second 720p shot with native audio that picks up from its last frame, using Meta Muse Video 2.

## Pricing

- Depends on parameters (`params.duration`, `params.video`).

Formula: `(Math.min((media_duration(params.video) ?? 30.0), 30.0) + (params.duration ?? 5)) * 0.08`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/muse-video-2/continue-video", "aspect_ratio": "16:9", "prompt": "The red panda climbs down the branch and sniffs a falling leaf.", "video": "https://static.sandbase.ai/examples/564a8dfa-3ead-41d6-8504-46f0974604f9/input/e91853d1-83ec-4f2b-8adc-472bcc3aba9c.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/muse-video-2/continue-video', {'aspect_ratio': '16:9', 'prompt': 'The red panda climbs down the branch and sniffs a falling leaf.', 'video': 'https://static.sandbase.ai/examples/564a8dfa-3ead-41d6-8504-46f0974604f9/input/e91853d1-83ec-4f2b-8adc-472bcc3aba9c.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/muse-video-2/continue-video", {
  "aspect_ratio": "16:9",
  "prompt": "The red panda climbs down the branch and sniffs a falling leaf.",
  "video": "https://static.sandbase.ai/examples/564a8dfa-3ead-41d6-8504-46f0974604f9/input/e91853d1-83ec-4f2b-8adc-472bcc3aba9c.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/muse-video-2/continue-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"prompt": "The red panda climbs down the branch and sniffs a falling leaf.",
	"video": "https://static.sandbase.ai/examples/564a8dfa-3ead-41d6-8504-46f0974604f9/input/e91853d1-83ec-4f2b-8adc-472bcc3aba9c.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | The clip to continue, at least 4 seconds long. Only its last 30 seconds are used. The output contains only the new clip.  |
| `audios` | array |  | Up to 5 voice or music clips, referred to as @Audio1, @Audio2, ... in the prompt. Only the first 30 seconds of each clip are used.  |
| `images` | array |  | Up to 20 reference images (characters, products, places, first frames), referred to as @Image1, @Image2, ... in the prompt.  |
| `prompt` | string | yes | Only what happens next; the new clip picks up from the last frame of the video. Say "Hard cut to" and a new place for a clean break. Refer to inputs as @Image1, ... and @Audio1, ...  |
| `duration` | integer |  | Length of the generated video in seconds (4-30). default `5`; range 4–30 |
| `resolution` | string |  | Resolution of the generated video. one of: `720p`; default `"720p"` |
| `aspect_ratio` | string |  | Aspect ratio of the generated video. Omit to use the supported ratio closest to the input. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |

## Details

Meta Muse Video 2 continues an existing clip: the new 4-30 second 720p shot with native audio picks up from the last frame. The output contains only the new clip.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Only what happens next. Say "Hard cut to" and a new place for a clean break. |
| `video` | video URL, required | — | At least 4 seconds. Only the last 30 seconds are used. |
| `images` | image URL[] (≤20) | — | Reference images, @Image1, @Image2, … |
| `audios` | audio URL[] (≤5) | — | Voice or music clips, @Audio1, … |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | — | Omit to use the ratio closest to the input video. |
| `duration` | integer 4–30 | 5 | Length of the new clip in seconds. |
| `resolution` | `720p` | `720p` | Only 720p is available. |
### Billing
$0.08 per second of input video processed (up to the last 30 seconds) plus $0.08 per second of new video.
| Input + new clip | Price |
|---|---:|
| 5s + 5s | $0.80 |
| 10s + 5s | $1.20 |
| 30s + 30s | $4.80 |
If the input duration cannot be read, it is billed as 30 seconds. Failed runs are not charged.
### Also on SandBase
Other Muse Video 2 endpoints: `meta/muse-video-2/text-to-video`, `meta/muse-video-2/image-to-video`, `meta/muse-video-2/reference-to-video`, `meta/muse-video-2/video-to-video`.

---
Machine-readable: [`catalog/models/meta/muse-video-2/continue-video.json`](../../../../catalog/models/meta/muse-video-2/continue-video.json) · Store page: https://www.sandbase.ai/model/meta/muse-video-2/continue-video
