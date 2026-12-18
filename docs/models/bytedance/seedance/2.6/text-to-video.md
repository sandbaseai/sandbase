# Seedance 2.6 Text to Video API: pricing, parameters and code examples

`bytedance/seedance/2.6/text-to-video` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $1.52 to $12.16 per run, depending on parameters · **Modes:** async

ByteDance's Seedance 2.6 text-to-video model generates native clips of 4 to 30 seconds at 720p, 1080p, or 4K with steadier motion, stronger prompt following, native audio, and camera control.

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
  -d '{"model": "bytedance/seedance/2.6/text-to-video", "aspect_ratio": "16:9", "duration": 5, "generate_audio": true, "prompt": "A mountain biker in a bright orange jersey and full-face helmet rides fast down a narrow red-rock ridge in Utah, hits a natural kicker and lands cleanly, dust spraying from the rear tyre. The camera follows from behind on a drone, then swings to a low side angle as the bike lands. Sound: tyres crunching on rock, the freewheel clicking, wind rushing past.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedance/2.6/text-to-video', {'aspect_ratio': '16:9', 'duration': 5, 'generate_audio': True, 'prompt': 'A mountain biker in a bright orange jersey and full-face helmet rides fast down a narrow red-rock ridge in Utah, hits a natural kicker and lands cleanly, dust spraying from the rear tyre. The camera follows from behind on a drone, then swings to a low side angle as the bike lands. Sound: tyres crunching on rock, the freewheel clicking, wind rushing past.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedance/2.6/text-to-video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "generate_audio": true,
  "prompt": "A mountain biker in a bright orange jersey and full-face helmet rides fast down a narrow red-rock ridge in Utah, hits a natural kicker and lands cleanly, dust spraying from the rear tyre. The camera follows from behind on a drone, then swings to a low side angle as the bike lands. Sound: tyres crunching on rock, the freewheel clicking, wind rushing past.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedance/2.6/text-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 5,
	"generate_audio": true,
	"prompt": "A mountain biker in a bright orange jersey and full-face helmet rides fast down a narrow red-rock ridge in Utah, hits a natural kicker and lands cleanly, dust spraying from the rear tyre. The camera follows from behind on a drone, then swings to a low side angle as the bike lands. Sound: tyres crunching on rock, the freewheel clicking, wind rushing past.",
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
| `prompt` | string | yes | The text prompt to generate a video from. default `"Photorealistic style: Under a clear blue sky, a vast expanse of white daisy fields stretches out. The camera gradually zooms in and finally fixates on a close-up of a single daisy, with several glistening dewdrops resting on its petals."` |
| `duration` | enum |  | Output duration in seconds (4-30), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 30 seconds and billed on the actual output length. one of: `auto`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `resolution` | string |  | The resolution of the video to generate. 4K renders more slowly and has a lower concurrency limit. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Defaults to 16:9. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`; default `"16:9"` |
| `generate_audio` | boolean |  | Whether to generate synchronized audio (voice, SFX, BGM) for the video. default `true` |

## Details

Seedance 2.6 is ByteDance's newest Seedance video model, with steadier high-motion action, better prompt following, and stronger character consistency than Seedance 2.5. Write the scene, including dialogue and sound, and get back a 4–30 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `duration` | `auto` / 4–30 | 5 | Output length in seconds (4–30), or `auto` to let the model choose. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | `16:9` | Output frame shape. |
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

- Describe subject, action, camera move, and light in order; add the sound last.
- Quote dialogue and name the speaker.
- For several shots, number them and give each a camera direction.

### Limits

- Clips are 4–30 seconds.
- Output is 720p, 1080p, or 4K; 480p and draft mode are not available on Seedance 2.6.
- 4K renders more slowly and runs fewer tasks at once; expect queueing under load.

### Also on SandBase

Other Seedance endpoints and tiers: `bytedance/seedance/2.6/image-to-video`, `bytedance/seedance/2.6/reference-to-video`, `bytedance/seedance/2.6/flash/text-to-video`, `bytedance/seedance/2.5/text-to-video`.

---
Machine-readable: [`catalog/models/bytedance/seedance/2.6/text-to-video.json`](../../../../../catalog/models/bytedance/seedance/2.6/text-to-video.json) · Store page: https://www.sandbase.ai/model/bytedance/seedance/2.6/text-to-video
