# HappyWan Text to Video API: pricing, parameters and code examples

`alibaba/happywan/text-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappywan%2Ftext-to-video#inspect)

**Price:** $0.1–$1.2 per run in these examples (actual price may fall outside this range) · **Modes:** async

HappyWan turns a text prompt into a video of up to 45 seconds at 24fps, with native dialogue, music, and sound effects.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `usage.duration`).

| parameters | USD |
|---|---|
| duration=2, resolution="480p" | 0.1 * |
| duration=2, resolution="720p" | 0.2 * |
| duration=2, resolution="1080p" | 0.4 * |
| duration=3, resolution="480p" | 0.15 * |
| duration=3, resolution="720p" | 0.3 * |
| duration=3, resolution="1080p" | 0.6 * |
| duration=4, resolution="480p" | 0.2 * |
| duration=4, resolution="720p" | 0.4 * |
| duration=4, resolution="1080p" | 0.8 * |
| duration=5, resolution="480p" | 0.25 * |
| duration=5, resolution="720p" | 0.5 * |
| duration=5, resolution="1080p" | 1 * |
| duration=6, resolution="480p" | 0.3 * |
| duration=6, resolution="720p" | 0.6 * |
| duration=6, resolution="1080p" | 1.2 * |

\* estimate: assumes output duration equals requested duration.

Formula: `Math.round(usage.duration ?? ((params.duration ?? 5) == "auto" ? 45.0 : (params.duration ?? 5))) * ((params.resolution ?? "720p") == "1080p" ? 0.2 : (params.resolution ?? "720p") == "480p" ? 0.05 : 0.1)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/text-to-video", "aspect_ratio": "16:9", "duration": 5, "prompt": "In a sunny Brooklyn park, a Black grandmother in a purple cardigan jogs beside her seven-year-old grandson in a red helmet as he wobbles on his first bike ride, she lets go of the seat and he pedals on his own, she claps and shouts, \"You'\''ve got it, keep going!\"", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/text-to-video', {'aspect_ratio': '16:9', 'duration': 5, 'prompt': 'In a sunny Brooklyn park, a Black grandmother in a purple cardigan jogs beside her seven-year-old grandson in a red helmet as he wobbles on his first bike ride, she lets go of the seat and he pedals on his own, she claps and shouts, "You\'ve got it, keep going!"', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happywan/text-to-video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "prompt": "In a sunny Brooklyn park, a Black grandmother in a purple cardigan jogs beside her seven-year-old grandson in a red helmet as he wobbles on his first bike ride, she lets go of the seat and he pedals on his own, she claps and shouts, \"You've got it, keep going!\"",
  "resolution": "720p"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "alibaba/happywan/text-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 5,
		"prompt": "In a sunny Brooklyn park, a Black grandmother in a purple cardigan jogs beside her seven-year-old grandson in a red helmet as he wobbles on his first bike ride, she lets go of the seat and he pedals on his own, she claps and shouts, \"You've got it, keep going!\"",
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
| `prompt` | string | yes | Text prompt for the generated video.  |
| `duration` | enum |  | Output duration in seconds (2-45), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 45 seconds and billed on the actual output length. one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose from the prompt. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Write a scene and get back a 2–45 second, 24fps clip with matching dialogue, music, and sound effects. No images or reference media are needed.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `duration` | 2–45 or `auto` | 5 | `auto` lets the model pick the length. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `adaptive` | `adaptive` follows the prompt and inputs. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

### Billing

You pay for output seconds only: $0.05 at 480p, $0.10 at 720p, $0.20 at 1080p. Input images, audio, and video are not metered.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 2s | $0.10 | $0.20 | $0.40 |
| 5s (default) | $0.25 | $0.50 | $1.00 |
| 10s | $0.50 | $1.00 | $2.00 |
| 45s | $2.25 | $4.50 | $9.00 |

With `duration: "auto"` the run is pre-authorized at 45 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Cover subject, action, setting, camera, light, and sound in one or two sentences each.
- Spell out camera timing, e.g. “holds for two seconds, then cranes up over the rooftops”.
- Quote dialogue and say who speaks it.

> At night a kitten trots along a wet rooftop; neon signs flicker across the city behind it. Low tracking shot that rises as it leaps a gap, soft rain and distant traffic.

### Limits

- This endpoint accepts no media inputs. To animate a picture use image-to-video; to steer with references use reference-to-video.

### Also on SandBase

Other HappyWan endpoints: [`alibaba/happywan/video`](video.md) (all modes in one schema), [`alibaba/happywan/image-to-video`](image-to-video.md), [`alibaba/happywan/reference-to-video`](reference-to-video.md), [`alibaba/happywan/video-edit`](video-edit.md), [`alibaba/happywan/video-extend`](video-extend.md).

---
Machine-readable: [`catalog/models/alibaba/happywan/text-to-video.json`](../../../../catalog/models/alibaba/happywan/text-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/text-to-video
