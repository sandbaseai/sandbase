# Seedance 2.6 Flash Image to Video API: pricing, parameters and code examples

`bytedance/seedance/2.6/flash/image-to-video` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.64 to $2.56 per run, depending on parameters · **Modes:** async

ByteDance's Seedance 2.6 Flash, the faster and lower-cost tier of Seedance 2.6, image-to-video model animates a first frame, with an optional last frame, into a native clip of 4 to 30 seconds at 720p or 1080p with native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `usage.duration`).

| parameters | USD |
|---|---|
| duration=4, resolution="720p" | 0.64 * |
| duration=4, resolution="1080p" | 1.28 * |
| duration=5, resolution="720p" | 0.8 * |
| duration=5, resolution="1080p" | 1.6 * |
| duration=6, resolution="720p" | 0.96 * |
| duration=6, resolution="1080p" | 1.92 * |
| duration=7, resolution="720p" | 1.12 * |
| duration=7, resolution="1080p" | 2.24 * |
| duration=8, resolution="720p" | 1.28 * |
| duration=8, resolution="1080p" | 2.56 * |

\* estimate: assumes output duration equals requested duration.

Formula: `((params.duration ?? 5) == 'auto' ? Math.round(usage.duration ?? 30.0) : (params.duration ?? 5)) * ((params.resolution ?? '720p') == '720p' ? 0.16 : (params.resolution ?? '720p') == '1080p' ? 0.32 : (0 / 0))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedance/2.6/flash/image-to-video", "duration": 5, "generate_audio": true, "image": "https://static.sandbase.ai/examples/59a12e16-31ef-4e4f-9a3f-466cd5ff1a8f/input/0e889473-2c0a-4510-ac67-a4a7e64c7566.jpg", "prompt": "She raises the wooden frame toward the sun and a few honeybees drift in and land on it; she laughs softly. Gentle handheld push-in, flowers swaying in the breeze. Sound: soft buzzing and meadow birdsong.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedance/2.6/flash/image-to-video', {'duration': 5, 'generate_audio': True, 'image': 'https://static.sandbase.ai/examples/59a12e16-31ef-4e4f-9a3f-466cd5ff1a8f/input/0e889473-2c0a-4510-ac67-a4a7e64c7566.jpg', 'prompt': 'She raises the wooden frame toward the sun and a few honeybees drift in and land on it; she laughs softly. Gentle handheld push-in, flowers swaying in the breeze. Sound: soft buzzing and meadow birdsong.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedance/2.6/flash/image-to-video", {
  "duration": 5,
  "generate_audio": true,
  "image": "https://static.sandbase.ai/examples/59a12e16-31ef-4e4f-9a3f-466cd5ff1a8f/input/0e889473-2c0a-4510-ac67-a4a7e64c7566.jpg",
  "prompt": "She raises the wooden frame toward the sun and a few honeybees drift in and land on it; she laughs softly. Gentle handheld push-in, flowers swaying in the breeze. Sound: soft buzzing and meadow birdsong.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedance/2.6/flash/image-to-video", sandbase.Params{
	"duration": 5,
	"generate_audio": true,
	"image": "https://static.sandbase.ai/examples/59a12e16-31ef-4e4f-9a3f-466cd5ff1a8f/input/0e889473-2c0a-4510-ac67-a4a7e64c7566.jpg",
	"prompt": "She raises the wooden frame toward the sun and a few honeybees drift in and land on it; she laughs softly. Gentle handheld push-in, flowers swaying in the breeze. Sound: soft buzzing and meadow birdsong.",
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
| `resolution` | string |  | The resolution of the video to generate. one of: `720p`, `1080p`; default `"720p"` |
| `generate_audio` | boolean |  | Whether to generate synchronized audio (voice, SFX, BGM) for the video. default `true` |

## Details

Seedance 2.6 Flash is the faster, lower-cost tier of Seedance 2.6 and, unlike Seedance 2.5 Flash, renders at 1080p as well as 720p. `image` becomes the first frame and the prompt directs motion, camera, and sound. Add `end_image` to set the final frame.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `image` | image file or URL, required | — | First frame. JPEG, PNG, or WebP. |
| `end_image` | image file or URL | — | Optional last frame. |
| `duration` | `auto` / 4–30 | 5 | Output length in seconds (4–30), or `auto` to let the model choose. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer -1–4294967295 | random | Fix it to compare prompt changes; `-1` is random. |

### Billing

You pay for output seconds: $0.16 at 720p, $0.32 at 1080p. Audio is included. With `duration: "auto"` the quote assumes 30 seconds and the final charge uses the generated length.

| Output | 720p | 1080p |
|---|---|---|
| 4s | $0.64 | $1.28 |
| 5s (default) | $0.80 | $1.60 |
| 10s | $1.60 | $3.20 |
| 15s | $2.40 | $4.80 |
| 30s | $4.80 | $9.60 |

Failed runs are not charged.

### Prompting

- Describe what moves and how the camera behaves, not what is already visible.
- With two frames, describe the transition between them.

### Limits

- Clips are 4–30 seconds.
- Output is 720p or 1080p; 480p and draft mode are not available on Seedance 2.6. For 4K, use the matching `bytedance/seedance/2.6/...` model.

### Also on SandBase

Other Seedance endpoints and tiers: `bytedance/seedance/2.6/flash/text-to-video`, `bytedance/seedance/2.6/flash/reference-to-video`, `bytedance/seedance/2.6/image-to-video`, `bytedance/seedance/2.5/flash/image-to-video`.

---
Machine-readable: [`catalog/models/bytedance/seedance/2.6/flash/image-to-video.json`](../../../../../../catalog/models/bytedance/seedance/2.6/flash/image-to-video.json) · Store page: https://www.sandbase.ai/model/bytedance/seedance/2.6/flash/image-to-video
