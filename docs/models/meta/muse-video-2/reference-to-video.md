# Meta Muse Video 2 Reference to Video API: pricing, parameters and code examples

`meta/muse-video-2/reference-to-video` · video generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.32 to $2.4 per run, depending on parameters · **Modes:** async

Generate 4-30 second 720p videos with native audio that keep characters, products, places, and voices consistent with up to 20 reference images and 5 audio clips, using Meta Muse Video 2.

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
  -d '{"model": "meta/muse-video-2/reference-to-video", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/42163fa9-d9ef-419f-951c-51b5ed8c7244.png", "https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/4e3d6c55-ae0d-4b1d-941a-cb00d92d894e.webp"], "prompt": "The man from @Image1 walks into the café from @Image2 and orders a coffee: \"Just black, please.\""}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/muse-video-2/reference-to-video', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/42163fa9-d9ef-419f-951c-51b5ed8c7244.png', 'https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/4e3d6c55-ae0d-4b1d-941a-cb00d92d894e.webp'], 'prompt': 'The man from @Image1 walks into the café from @Image2 and orders a coffee: "Just black, please."'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/muse-video-2/reference-to-video", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/42163fa9-d9ef-419f-951c-51b5ed8c7244.png",
    "https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/4e3d6c55-ae0d-4b1d-941a-cb00d92d894e.webp"
  ],
  "prompt": "The man from @Image1 walks into the café from @Image2 and orders a coffee: \"Just black, please.\""
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/muse-video-2/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"images": []any{"https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/42163fa9-d9ef-419f-951c-51b5ed8c7244.png", "https://static.sandbase.ai/examples/fad99de7-25d3-446c-83ed-5d8a818d1965/input/4e3d6c55-ae0d-4b1d-941a-cb00d92d894e.webp"},
	"prompt": "The man from @Image1 walks into the café from @Image2 and orders a coffee: \"Just black, please.\"",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audios` | array |  | Up to 5 voice or music clips, referred to as @Audio1, @Audio2, ... in the prompt. Only the first 30 seconds of each clip are used.  |
| `images` | array |  | Up to 20 reference images (characters, products, places, first frames), referred to as @Image1, @Image2, ... in the prompt.  |
| `prompt` | string | yes | What happens in the clip. Refer to inputs as @Image1, @Image2, ... and @Audio1, @Audio2, ...  |
| `duration` | integer |  | Length of the generated video in seconds (4-30). default `5`; range 4–30 |
| `resolution` | string |  | Resolution of the generated video. one of: `720p`; default `"720p"` |
| `aspect_ratio` | string |  | Aspect ratio of the generated video. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |

## Details

Meta Muse Video 2 generates a 4-30 second 720p clip with native audio that keeps characters, products, places, and voices consistent with your references.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Refer to inputs as @Image1, @Image2, … and @Audio1, … |
| `images` | image URL[] (≤20) | — | Characters, products, places, or first frames. |
| `audios` | audio URL[] (≤5) | — | Voice or music clips; first 30 seconds of each are used. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `duration` | integer 4–30 | 5 | Output length in seconds. |
| `resolution` | `720p` | `720p` | Only 720p is available. |
### Billing
$0.08 per second of generated video. Reference images and audio are not billed.
| Output | Price |
|---|---:|
| 5s (default) | $0.40 |
| 10s | $0.80 |
| 30s | $2.40 |
Failed runs are not charged.
### Prompting
- Give each reference a role: "@Image1 is the chef, @Image2 is the kitchen, @Audio1 is her voice".
### Also on SandBase
Other Muse Video 2 endpoints: `meta/muse-video-2/text-to-video`, `meta/muse-video-2/image-to-video`, `meta/muse-video-2/continue-video`, `meta/muse-video-2/video-to-video`.

---
Machine-readable: [`catalog/models/meta/muse-video-2/reference-to-video.json`](../../../../catalog/models/meta/muse-video-2/reference-to-video.json) · Store page: https://www.sandbase.ai/model/meta/muse-video-2/reference-to-video
