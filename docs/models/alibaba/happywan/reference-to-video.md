# HappyWan Reference to Video API: pricing, parameters and code examples

`alibaba/happywan/reference-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappywan%2Freference-to-video#inspect)

**Price:** variable (reference: $0.5) · **Modes:** async

HappyWan generates up to 45-second videos with native audio from reference images, videos, and audio, keeping subjects, motion, and voice consistent with the references.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.videos`, `usage.duration`).

Formula: see the JSON record.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

**Input combinations**

- Provide at least one nonempty array: images, videos or audios.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/reference-to-video", "aspect_ratio": "16:9", "duration": 5, "images": ["https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/0c4ac695-67b6-4312-bca2-f638a91bd5eb.jpg", "https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/ffebc04c-5f79-4c53-8384-3ebdfcf1f5d5.jpg"], "prompt": "The woman from Image 1 paddles the red kayak from Image 2 across a calm Norwegian fjord, steep green cliffs and a waterfall behind, she smiles at the camera, paddle dripping", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/reference-to-video', {'aspect_ratio': '16:9', 'duration': 5, 'images': ['https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/0c4ac695-67b6-4312-bca2-f638a91bd5eb.jpg', 'https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/ffebc04c-5f79-4c53-8384-3ebdfcf1f5d5.jpg'], 'prompt': 'The woman from Image 1 paddles the red kayak from Image 2 across a calm Norwegian fjord, steep green cliffs and a waterfall behind, she smiles at the camera, paddle dripping', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happywan/reference-to-video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "images": [
    "https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/0c4ac695-67b6-4312-bca2-f638a91bd5eb.jpg",
    "https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/ffebc04c-5f79-4c53-8384-3ebdfcf1f5d5.jpg"
  ],
  "prompt": "The woman from Image 1 paddles the red kayak from Image 2 across a calm Norwegian fjord, steep green cliffs and a waterfall behind, she smiles at the camera, paddle dripping",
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
	result, err := c.Run(ctx, "alibaba/happywan/reference-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 5,
		"images": []any{"https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/0c4ac695-67b6-4312-bca2-f638a91bd5eb.jpg", "https://static.sandbase.ai/examples/baa0e65c-c869-4556-9153-5fda123b14d9/input/ffebc04c-5f79-4c53-8384-3ebdfcf1f5d5.jpg"},
		"prompt": "The woman from Image 1 paddles the red kayak from Image 2 across a calm Norwegian fjord, steep green cliffs and a waterfall behind, she smiles at the camera, paddle dripping",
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
| `audios` | array |  | Up to 10 reference audio URLs or Base64 data URIs (WAV or MP3; 2-45s each, 45s total, under 15MB each). Cannot be combined with `image` or `end_image`.  |
| `images` | array |  | Up to 50 reference image URLs or Base64 data URIs (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB each, 240-8000px per side). Refer to them in the prompt as Image 1, Image 2, and so on. Provide at least one…  |
| `prompt` | string | yes | Text prompt directing how the reference media is used. Reference media can be addressed positionally, e.g. 'the subject in Image 1 walks past Video 1'. Optional when media is provided.  |
| `videos` | array |  | Up to 10 reference video URLs (MP4 or MOV; 2-45s each, 45s total, 24-60 fps, under 200MB each). Cannot be combined with `image` or `end_image`.  |
| `duration` | enum |  | Output duration in seconds (2-45), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 45 seconds and billed on the actual output length. one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose from the prompt and reference inputs. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Generate a new shot that reuses what you already have: faces and products from images, motion and framing from clips, voices and music from audio. The prompt decides how the references come together.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `images` | image URL[] (≤50) | — | Referenced as Image 1, Image 2, … |
| `videos` | video URL[] (≤10) | — | MP4/MOV, 2–45s each, 45s total, 24–60fps, ≤200MB. Referenced as Video 1, … |
| `audios` | audio URL[] (≤10) | — | WAV/MP3, 2–45s each, 45s total, ≤15MB. Referenced as Audio 1, … |
| `duration` | 2–45 or `auto` | 5 | `auto` lets the model pick the length. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `adaptive` | `adaptive` follows the prompt and inputs. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

Send at least one of `images`, `videos`, or `audios`; any combination works.

### Billing

Billed seconds are the output length plus the total length of any reference `videos` (rounded up, counted up to 45s): $0.05 at 480p, $0.10 at 720p, $0.20 at 1080p. Input images and audio are not metered. If the reference video length cannot be read, 15s is assumed.

| Request | 480p | 720p | 1080p |
|---|---|---|---|
| 5s output (default) | $0.25 | $0.50 | $1.00 |
| 10s output | $0.50 | $1.00 | $2.00 |
| 45s output | $2.25 | $4.50 | $9.00 |
| 5s output + 8s reference video | $0.65 | $1.30 | $2.60 |
| 5s output + 15s reference videos | $1.00 | $2.00 | $4.00 |

With `duration: "auto"` the run is pre-authorized at 45 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Give every reference a job: “Image 1 is the cyclist, Video 1 provides the camera move.”
- Several images of the same subject from different angles hold identity better than one.
- Keep reference audio short and focused on the voice or sound you want carried over.

> Image 1 is the cyclist; Video 1 supplies the camera movement. She rides through a rainy city at night in the same red jacket, with quiet traffic in the background.

### Limits

- Up to 50 images, 10 videos (45s total), and 10 audio clips (45s total).
- Reference video length plus output length must stay within 45 seconds.
- First/last frames are not accepted here; use image-to-video.

### Also on SandBase

Other HappyWan endpoints: [`alibaba/happywan/video`](video.md) (all modes in one schema), [`alibaba/happywan/text-to-video`](text-to-video.md), [`alibaba/happywan/image-to-video`](image-to-video.md), [`alibaba/happywan/video-edit`](video-edit.md), [`alibaba/happywan/video-extend`](video-extend.md).

---
Machine-readable: [`catalog/models/alibaba/happywan/reference-to-video.json`](../../../../catalog/models/alibaba/happywan/reference-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/reference-to-video
