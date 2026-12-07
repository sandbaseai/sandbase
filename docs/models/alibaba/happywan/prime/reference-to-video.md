# HappyWan Prime Reference to Video API: pricing, parameters and code examples

`alibaba/happywan/prime/reference-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.7 per call · **Modes:** async

HappyWan Prime generates up to 30-second videos with native audio from reference images, videos, and audio, keeping subjects, motion, and voice consistent with the references. Currently powered by Alibaba Wan 3.0 Prime.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.videos`, `usage.duration`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/prime/reference-to-video", "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/prime/reference-to-video', {'prompt': 'A red fox runs through a snowy forest at sunrise, cinematic tracking shot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/happywan/prime/reference-to-video", {
  "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/happywan/prime/reference-to-video", sandbase.Params{
	"prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed (0-2147483647) for reproducible results. Omit for a random seed; the same seed may still produce slightly different results. range 0–2147483647 |
| `audios` | array |  | Up to 5 reference audio URLs (WAV or MP3; 1-15s each, 15s total, under 15MB each). Cannot be combined with `image` or `end_image`.  |
| `images` | array |  | Up to 10 reference image URLs (JPEG, PNG, BMP, or WebP; up to 20MB each, 240-8000px per side). Refer to them in the prompt as Image 1, Image 2, and so on. Provide at least one of `images`, `videos`, or `audios`.  |
| `prompt` | string | yes | Text prompt directing how the reference media is used. Reference media can be addressed positionally, e.g. 'the subject in Image 1 walks past Video 1'.  |
| `videos` | array |  | Up to 5 reference video URLs (MP4 or MOV; 1-15s each, 15s total, under 100MB each). Cannot be combined with `image` or `end_image`.  |
| `duration` | enum |  | Output duration in seconds (2-30), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 30 seconds and billed on the actual output length. one of: `auto`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose from the prompt and reference inputs. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |
| `prompt_extend` | boolean |  | Let the model rewrite your prompt with an LLM before generating. Helps short prompts but adds latency. Set false to use the prompt exactly as written. default `true` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

HappyWan Prime currently runs on Alibaba Wan 3.0 Prime. Output is billed at the same per-second rate as `alibaba/wan/3.0/prime/reference-to-video`. Input video bills at 60% of that rate.

Generate a new shot that reuses what you already have: faces and products from images, motion and framing from clips, voices and music from audio. The prompt decides how the references come together.

Prime is the faster HappyWan tier: the same inputs and output quality as standard HappyWan, with significantly shorter end-to-end generation time and a higher per-second rate. Use standard HappyWan for batch or background jobs where turnaround does not matter.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `images` | image URL[] (≤10) | — | Referenced as Image 1, Image 2, … |
| `videos` | video URL[] (≤5) | — | MP4/MOV, 1–15s each, 15s total, ≤100MB. Referenced as Video 1, … |
| `audios` | audio URL[] (≤5) | — | WAV/MP3, 1–15s each, 15s total, ≤15MB. Referenced as Audio 1, … |
| `duration` | 2–30 or `auto` | 5 | `auto` lets the model pick the length. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `adaptive` / `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `adaptive` | `adaptive` follows the prompt and inputs. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer 0–2147483647 | random | Fix it to compare prompt changes. |
| `prompt_extend` | boolean | true | LLM rewrites the prompt before generating. Set false to keep it verbatim. |

Send at least one of `images`, `videos`, or `audios`; any combination works.

### Billing

Output seconds bill at $0.068 at 480p, $0.14 at 720p, $0.28 at 1080p. Reference `videos` bill at the lower input rate, $0.0408 at 480p, $0.084 at 720p, $0.168 at 1080p, on their total length (rounded up, counted up to 15s). Input images and audio are not metered. If the reference video length cannot be read, 15s is assumed.

| Request | 480p | 720p | 1080p |
|---|---|---|---|
| 5s output (default) | $0.34 | $0.70 | $1.40 |
| 10s output | $0.68 | $1.40 | $2.80 |
| 30s output | $2.04 | $4.20 | $8.40 |
| 5s output + 8s reference video | $0.6664 | $1.372 | $2.744 |
| 5s output + 15s reference videos | $0.952 | $1.96 | $3.92 |

With `duration: "auto"` the run is pre-authorized at 30 seconds, then settled on the length that was actually generated. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Give every reference a job: “Image 1 is the cyclist, Video 1 provides the camera move.”
- Several images of the same subject from different angles hold identity better than one.
- Keep reference audio short and focused on the voice or sound you want carried over.

> Image 1 is the cyclist; Video 1 supplies the camera movement. She rides through a rainy city at night in the same red jacket, with quiet traffic in the background.

### Limits

- Up to 10 images, 5 videos (15s total), and 5 audio clips (15s total).
- Reference video length plus output length must stay within 30 seconds.
- First/last frames are not accepted here; use image-to-video.

### Also on SandBase

Other HappyWan Prime endpoints: `alibaba/happywan/prime/video` (all modes in one schema), `alibaba/happywan/prime/text-to-video`, `alibaba/happywan/prime/image-to-video`, `alibaba/happywan/prime/video-edit`, `alibaba/happywan/prime/video-extend`. Standard tier: `alibaba/wan/3.0/reference-to-video`.

---
Machine-readable: [`catalog/models/alibaba/happywan/prime/reference-to-video.json`](../../../../../catalog/models/alibaba/happywan/prime/reference-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/prime/reference-to-video
