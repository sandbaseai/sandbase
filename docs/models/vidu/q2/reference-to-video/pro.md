# Vidu Q2 Reference to Video Pro API: pricing, parameters and code examples

`vidu/q2/reference-to-video/pro` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.2 to $1 per run, depending on parameters · **Modes:** async

Vidu Q2 Pro reference-to-video generates a 1 to 8 second clip from reference images and reference videos at 540p to 1080p, with optional background music.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, resolution="540p" | 0.2 |
| duration=1, resolution="720p" | 0.3 |
| duration=1, resolution="1080p" | 0.3 |
| duration=4, resolution="540p" | 0.2 |
| duration=4, resolution="720p" | 0.3 |
| duration=4, resolution="1080p" | 0.6 |
| duration=8, resolution="540p" | 0.25 |
| duration=8, resolution="720p" | 0.3 |
| duration=8, resolution="1080p" | 1 |

Formula: `(params.resolution ?? "720p") == "1080p" ? 0.20 + (params.duration ?? 4) * 0.10 : (params.resolution ?? "720p") == "720p" ? 0.30 : Math.max(0.20, 0.05 + (params.duration ?? 4) * 0.025)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q2/reference-to-video/pro", "prompt": "@Figure 1 Character Reference@Refer to the special effects, movements, and camera work of Video 1."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q2/reference-to-video/pro', {'prompt': '@Figure 1 Character Reference@Refer to the special effects, movements, and camera work of Video 1.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/q2/reference-to-video/pro", {
  "prompt": "@Figure 1 Character Reference@Refer to the special effects, movements, and camera work of Video 1."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/q2/reference-to-video/pro", sandbase.Params{
	"prompt": "@Figure 1 Character Reference@Refer to the special effects, movements, and camera work of Video 1.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bgm` | boolean |  | Whether to add background music to the generated video default `false` |
| `seed` | integer |  | Random seed for reproducibility. If None, a random seed is chosen.  |
| `prompt` | string | yes | Text prompt for video generation, max 2000 characters  |
| `duration` | integer |  | Duration of the video in seconds (0 for automatic duration) default `4`; range 1–8 |
| `resolution` | string |  | Output video resolution one of: `540p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`; default `"16:9"` |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |
| `reference_image_urls` | array |  | URLs of the reference images for subject appearance. If videos are provided, up to 4 images are allowed; otherwise up to 7 images.  |
| `reference_video_urls` | array |  | URLs of the reference videos for video editing or motion reference. Supports up to 2 videos.  |

## Details

Vidu Q2 Pro reference-to-video generates a 1 to 8 second clip from reference images and reference videos at 540p to 1080p, with optional background music.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `resolution` | `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | integer 1–8 | 4 | Output length in seconds. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `bgm` | boolean | false | Add background music. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
| `reference_image_urls` | array | — | Reference image URLs; the subjects are kept in the output (up to 7; 4 when videos are given). |
| `reference_video_urls` | array | — | Up to 2 reference video URLs for motion or editing. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Duration | 540p | 720p | 1080p |
|---|---|---|---|
| 1s | $0.20 | $0.30 | $0.30 |
| 4s (default) | $0.20 | $0.30 | $0.60 |
| 8s | $0.25 | $0.30 | $1.00 |
Failed runs are not charged.
### Prompting
- Use clean reference images of each subject and describe how they interact.
### Also on SandBase
Related: `vidu/q2/image-to-video/pro`, `vidu/q2/image-to-video/turbo`, `vidu/q2/reference-to-image`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/q2/reference-to-video/pro.json`](../../../../../catalog/models/vidu/q2/reference-to-video/pro.json) · Store page: https://www.sandbase.ai/model/vidu/q2/reference-to-video/pro
