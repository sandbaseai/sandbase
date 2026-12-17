# HappyWan Prime Text to Video API: pricing, parameters and code examples

`alibaba/happywan/prime/text-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.28 to $2.33199 per run, depending on parameters · **Modes:** async

HappyWan Prime turns a text prompt into a video of up to 45 seconds at 24fps, with native dialogue, music, and sound effects.

## Pricing

- Depends on parameters (`params.duration`, `params.dynamic_range`, `params.resolution`, `usage.duration`).

| parameters | USD |
|---|---|
| defaults | 0.7 * |
| duration=2 | 0.28 * |
| duration=3 | 0.42 * |
| duration=4 | 0.56 * |
| duration=5 | 0.7 * |
| duration=6 | 0.84 * |
| dynamic_range="sdr" | 0.7 * |
| dynamic_range="hdr" | 0.7 * |
| dynamic_range="default" | 0.7 * |
| resolution="480p" | 0.34 * |
| resolution="720p" | 0.7 * |
| resolution="1080p" | 1.4 * |
| resolution="4k" | 2.33199 * |

\* estimate: assumes output duration equals requested duration.

Formula: `Math.round(usage.duration ?? ((params.duration ?? 5) == "auto" ? 45.0 : (params.duration ?? 5))) * ((params.resolution ?? "720p") == "4k" ? ((params.dynamic_range ?? "sdr") == "hdr" ? 0.537065 : 0.466398) : (params.resolution ?? "720p") == "1080p" ? 0.28 : (params.resolution ?? "720p") == "480p" ? 0.068 : 0.14)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/text-to-video", "aspect_ratio": "16:9", "duration": 5, "prompt": "On the Charles Bridge in Prague, a street magician with a grey waistcoat and a curled moustache shows a silver coin to a curious ten-year-old girl with curly brown hair, closes his hand and opens it empty, she gasps, he winks and says, \"Look behind your ear.\" Light accordion music, golden afternoon", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/text-to-video', {'aspect_ratio': '16:9', 'duration': 5, 'prompt': 'On the Charles Bridge in Prague, a street magician with a grey waistcoat and a curled moustache shows a silver coin to a curious ten-year-old girl with curly brown hair, closes his hand and opens it empty, she gasps, he winks and says, "Look behind your ear." Light accordion music, golden afternoon', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/prime/text-to-video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "prompt": "On the Charles Bridge in Prague, a street magician with a grey waistcoat and a curled moustache shows a silver coin to a curious ten-year-old girl with curly brown hair, closes his hand and opens it empty, she gasps, he winks and says, \"Look behind your ear.\" Light accordion music, golden afternoon",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/prime/text-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 5,
	"prompt": "On the Charles Bridge in Prague, a street magician with a grey waistcoat and a curled moustache shows a silver coin to a curious ten-year-old girl with curly brown hair, closes his hand and opens it empty, she gasps, he winks and says, \"Look behind your ear.\" Light accordion music, golden afternoon",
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
| `prompt` | string | yes | Text prompt for the generated video.  |
| `duration` | enum |  | Output duration in seconds (2-45), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 45 seconds and billed on the actual output length. one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Defaults to 16:9. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |
| `dynamic_range` | string |  | 4K only. Omit or use default for SDR. Select hdr for HDR. 4K supports MP4 output only. one of: `sdr`, `hdr`, `default` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Write a scene and get back a 2–45 second, 24fps clip with matching dialogue, music, and sound effects. No images or reference media are needed.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `duration` | 2–45 or `auto` | 5 | `auto` lets the model pick the length. |
| `resolution` | `480p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `dynamic_range` | `sdr` / `hdr` | — | Optional for `4k`. Omit or pass `default` for SDR. Omit at other resolutions. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `adaptive` | `adaptive` follows the prompt and inputs. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

### Billing

For 4K output through `/v1/run`, set `"resolution": "4k"`. SDR is the default. Add `"dynamic_range": "hdr"` for HDR. Output is MP4.

4K output costs $0.466398 per second for SDR and $0.537065 per second for HDR.

You pay for output seconds only: $0.068 at 480p, $0.14 at 720p, $0.28 at 1080p. Input images, audio, and video are not metered.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 2s | $0.136 | $0.28 | $0.56 |
| 5s (default) | $0.34 | $0.70 | $1.40 |
| 10s | $0.68 | $1.40 | $2.80 |
| 45s | $3.06 | $6.30 | $12.60 |

With `duration: "auto"` the run is pre-authorized at 45 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Cover subject, action, setting, camera, light, and sound in one or two sentences each.
- Spell out camera timing, e.g. “holds for two seconds, then cranes up over the rooftops”.
- Quote dialogue and say who speaks it.

> At night a kitten trots along a wet rooftop; neon signs flicker across the city behind it. Low tracking shot that rises as it leaps a gap, soft rain and distant traffic.

### Limits

- This endpoint accepts no media inputs. To animate a picture use image-to-video; to steer with references use reference-to-video.

### Also on SandBase

Other HappyWan Prime endpoints: `alibaba/happywan/prime/video` (all modes in one schema), `alibaba/happywan/prime/image-to-video`, `alibaba/happywan/prime/reference-to-video`, `alibaba/happywan/prime/video-edit`, `alibaba/happywan/prime/video-extend`. Standard tier: `alibaba/wan/3.0/text-to-video`.

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/text-to-video.json`](../../../../../catalog/models/alibaba/happywan/prime/text-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/text-to-video
