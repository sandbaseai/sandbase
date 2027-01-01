# HappyWan Prime Image to Video API: pricing, parameters and code examples

`alibaba/happywan/prime/image-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappywan%2Fprime%2Fimage-to-video#inspect)

**Price:** $0.28–$2.33199 per run in these examples (actual price may fall outside this range) · **Modes:** async

HappyWan Prime - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement, and optional audio generation.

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

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Fprime%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Fprime%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

**Input combinations**

- Only set dynamic_range with resolution=4k.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/image-to-video", "duration": 5, "image": "https://static.sandbase.ai/examples/6ca6d0e4-e5fc-41b2-8d3f-0b6e526a38f9/input/5953f1ee-0caf-44ef-bd00-0e95ca29943c.jpg", "prompt": "The bulldog tilts its head at the camera, then shakes off the raindrops so they spray from its raincoat, rain pattering on the balcony", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/image-to-video', {'duration': 5, 'image': 'https://static.sandbase.ai/examples/6ca6d0e4-e5fc-41b2-8d3f-0b6e526a38f9/input/5953f1ee-0caf-44ef-bd00-0e95ca29943c.jpg', 'prompt': 'The bulldog tilts its head at the camera, then shakes off the raindrops so they spray from its raincoat, rain pattering on the balcony', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happywan/prime/image-to-video", {
  "duration": 5,
  "image": "https://static.sandbase.ai/examples/6ca6d0e4-e5fc-41b2-8d3f-0b6e526a38f9/input/5953f1ee-0caf-44ef-bd00-0e95ca29943c.jpg",
  "prompt": "The bulldog tilts its head at the camera, then shakes off the raindrops so they spray from its raincoat, rain pattering on the balcony",
  "resolution": "720p"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "alibaba/happywan/prime/image-to-video", sandbase.Params{
		"duration": 5,
		"image": "https://static.sandbase.ai/examples/6ca6d0e4-e5fc-41b2-8d3f-0b6e526a38f9/input/5953f1ee-0caf-44ef-bd00-0e95ca29943c.jpg",
		"prompt": "The bulldog tilts its head at the camera, then shakes off the raindrops so they spray from its raincoat, rain pattering on the balcony",
		"resolution": "720p",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | URL of the image used as the first frame (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB; Base64 data URIs accepted). Cannot be combined with `images`, `videos`, or `audios`.  |
| `prompt` | string |  | Text prompt describing the motion to generate. Optional when media is provided.  |
| `duration` | enum |  | Output duration in seconds (2-45), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 45 seconds and billed on the actual output length. one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `end_image` | string |  | URL of the image used as the last frame (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB; Base64 data URIs accepted). Cannot be combined with `images`, `videos`, or `audios`.  |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input image. `UHD` and `DCI` require `4k`. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `UHD`, `DCI` |
| `dynamic_range` | string |  | 4K only. Omit or use default for SDR. Select hdr for HDR. 4K supports MP4 output only. one of: `sdr`, `hdr`, `default` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Start a clip from your own picture. `image` becomes the exact first frame; add `end_image` and the model interpolates the motion between the two. Clips run 2–45 seconds with native audio.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Up to 25,000 characters; longer prompts are truncated. |
| `image` | image URL, required | — | First frame. JPEG/PNG/BMP/WebP/HEIC/HEIF/TIFF/GIF, 240–8000px per side, ≤30MB. |
| `end_image` | image URL | — | Last frame; needs `image`. |
| `duration` | 2–45 or `auto` | 5 | `auto` lets the model pick the length. |
| `resolution` | `480p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `dynamic_range` | `sdr` / `hdr` | — | Optional for `4k`. Omit or pass `default` for SDR. Omit at other resolutions. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` / `UHD` / `DCI` | `adaptive` | `adaptive` follows the prompt and inputs. `UHD` (16:9) and `DCI` (17:9) require `4k`. |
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

- Describe what moves, not what is already visible: “she turns toward the lens as wind lifts her scarf”.
- With two frames, keep them compatible in framing and lighting, or describe the transition explicitly.
- Leave `aspect_ratio` on `adaptive` to keep the image's own proportions.

> The subject slowly turns toward the camera as a breeze moves the fabric; subtle handheld push-in, natural daylight, no dialogue.

### Limits

- Reference images, videos, and audio are not accepted here; use reference-to-video instead.

### Also on SandBase

Other HappyWan Prime endpoints: [`alibaba/happywan/prime/video`](video.md) (all modes in one schema), [`alibaba/happywan/prime/text-to-video`](text-to-video.md), [`alibaba/happywan/prime/reference-to-video`](reference-to-video.md), [`alibaba/happywan/prime/video-edit`](video-edit.md), [`alibaba/happywan/prime/video-extend`](video-extend.md). Standard tier: [`alibaba/wan/3.0/image-to-video`](../../wan/3.0/image-to-video.md).

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/image-to-video.json`](../../../../../catalog/models/alibaba/happywan/prime/image-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/image-to-video
