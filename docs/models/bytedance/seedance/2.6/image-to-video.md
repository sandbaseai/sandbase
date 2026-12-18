# Seedance 2.6 Image to Video API: pricing, parameters and code examples

`bytedance/seedance/2.6/image-to-video` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $1.52 to $12.16 per run, depending on parameters · **Modes:** async

ByteDance's Seedance 2.6 image-to-video model animates a first frame, with an optional last frame, into a native clip of 4 to 30 seconds at 720p, 1080p, or 4K with native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `usage.duration`).

| parameters | USD |
|---|---|
| duration=4, resolution="720p" | 1.52 * |
| duration=4, resolution="1080p" | 3.8 * |
| duration=4, resolution="4k" | 6.08 * |
| duration=5, resolution="720p" | 1.9 * |
| duration=5, resolution="1080p" | 4.75 * |
| duration=5, resolution="4k" | 7.6 * |
| duration=6, resolution="720p" | 2.28 * |
| duration=6, resolution="1080p" | 5.7 * |
| duration=6, resolution="4k" | 9.12 * |
| duration=7, resolution="720p" | 2.66 * |
| duration=7, resolution="1080p" | 6.65 * |
| duration=7, resolution="4k" | 10.64 * |
| duration=8, resolution="720p" | 3.04 * |
| duration=8, resolution="1080p" | 7.6 * |
| duration=8, resolution="4k" | 12.16 * |

\* estimate: assumes output duration equals requested duration.

Formula: `((params.duration ?? 5) == 'auto' ? Math.round(usage.duration ?? 30.0) : (params.duration ?? 5)) * ((params.resolution ?? '720p') == '720p' ? 0.38 : (params.resolution ?? '720p') == '1080p' ? 0.95 : (params.resolution ?? '720p') == '4k' ? 1.52 : (0 / 0))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedance/2.6/image-to-video", "duration": 5, "end_image": "https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/73af43d5-a9f3-4bae-8b75-6cf35d218daf.jpg", "generate_audio": false, "image": "https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/29c0ea1b-4816-42c3-a330-28ac8db63cf2.jpg", "prompt": "Time passes from dawn to midday as the red kayak slides off the shore and paddles out across the lake, the light warming and clouds drifting over the peaks. Smooth slow aerial pull-back.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedance/2.6/image-to-video', {'duration': 5, 'end_image': 'https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/73af43d5-a9f3-4bae-8b75-6cf35d218daf.jpg', 'generate_audio': False, 'image': 'https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/29c0ea1b-4816-42c3-a330-28ac8db63cf2.jpg', 'prompt': 'Time passes from dawn to midday as the red kayak slides off the shore and paddles out across the lake, the light warming and clouds drifting over the peaks. Smooth slow aerial pull-back.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedance/2.6/image-to-video", {
  "duration": 5,
  "end_image": "https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/73af43d5-a9f3-4bae-8b75-6cf35d218daf.jpg",
  "generate_audio": false,
  "image": "https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/29c0ea1b-4816-42c3-a330-28ac8db63cf2.jpg",
  "prompt": "Time passes from dawn to midday as the red kayak slides off the shore and paddles out across the lake, the light warming and clouds drifting over the peaks. Smooth slow aerial pull-back.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedance/2.6/image-to-video", sandbase.Params{
	"duration": 5,
	"end_image": "https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/73af43d5-a9f3-4bae-8b75-6cf35d218daf.jpg",
	"generate_audio": false,
	"image": "https://static.sandbase.ai/examples/c38b3bed-3a07-4f4a-b1e9-95eb90d1e910/input/29c0ea1b-4816-42c3-a330-28ac8db63cf2.jpg",
	"prompt": "Time passes from dawn to midday as the red kayak slides off the shore and paddles out across the lake, the light warming and clouds drifting over the peaks. Smooth slow aerial pull-back.",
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
| `seed` | integer |  | Random seed for reproducible results. Omit or use -1 for a random seed. range -1–4294967295 |
| `image` | string | yes | The starting image (first frame), as a file or URL. JPEG, PNG, or WebP.  |
| `prompt` | string | yes | The text prompt to generate a video from. default `"Create a 360-degree orbiting camera shot based on this photo."` |
| `duration` | enum |  | Output duration in seconds (4-30), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 30 seconds and billed on the actual output length. one of: `auto`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `end_image` | string |  | Optional ending image (last frame), as a file or URL.  |
| `resolution` | string |  | The resolution of the video to generate. 4K renders more slowly and has a lower concurrency limit. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `generate_audio` | boolean |  | Whether to generate synchronized audio (voice, SFX, BGM) for the video. default `true` |

## Details

Seedance 2.6 is ByteDance's newest Seedance video model, with steadier high-motion action, better prompt following, and stronger character consistency than Seedance 2.5. `image` becomes the first frame and the prompt directs motion, camera, and sound. Add `end_image` to set the final frame.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `image` | image file or URL, required | — | First frame. JPEG, PNG, or WebP. |
| `end_image` | image file or URL | — | Optional last frame. |
| `duration` | `auto` / 4–30 | 5 | Output length in seconds (4–30), or `auto` to let the model choose. |
| `resolution` | `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer -1–4294967295 | random | Fix it to compare prompt changes; `-1` is random. |

### Billing

You pay for output seconds: $0.38 at 720p, $0.95 at 1080p, $1.52 at 4K. Audio is included. With `duration: "auto"` the quote assumes 30 seconds and the final charge uses the generated length.

| Output | 720p | 1080p | 4K |
|---|---|---|---|
| 4s | $1.52 | $3.80 | $6.08 |
| 5s (default) | $1.90 | $4.75 | $7.60 |
| 10s | $3.80 | $9.50 | $15.20 |
| 15s | $5.70 | $14.25 | $22.80 |
| 30s | $11.40 | $28.50 | $45.60 |

Failed runs are not charged.

### Prompting

- Describe what moves and how the camera behaves, not what is already visible.
- With two frames, describe the transition between them.

### Limits

- Clips are 4–30 seconds.
- Output is 720p, 1080p, or 4K; 480p and draft mode are not available on Seedance 2.6.
- 4K renders more slowly and runs fewer tasks at once; expect queueing under load.

### Also on SandBase

Other Seedance endpoints and tiers: `bytedance/seedance/2.6/text-to-video`, `bytedance/seedance/2.6/reference-to-video`, `bytedance/seedance/2.6/flash/image-to-video`, `bytedance/seedance/2.5/image-to-video`.

---
Machine-readable: [`catalog/models/bytedance/seedance/2.6/image-to-video.json`](../../../../../catalog/models/bytedance/seedance/2.6/image-to-video.json) · Store page: https://www.sandbase.ai/model/bytedance/seedance/2.6/image-to-video
