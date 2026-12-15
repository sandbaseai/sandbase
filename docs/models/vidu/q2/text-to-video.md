# Vidu Q2 Text to Video API: pricing, parameters and code examples

`vidu/q2/text-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 to $0.9 per run, depending on parameters · **Modes:** async

Vidu Q2 text-to-video generates a 2 to 8 second clip from a text prompt at 360p to 1080p, with optional background music.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=2, resolution="360p" | 0.1 |
| duration=2, resolution="520p" | 0.2 |
| duration=2, resolution="720p" | 0.3 |
| duration=2, resolution="1080p" | 0.4 |
| duration=3, resolution="360p" | 0.1 |
| duration=3, resolution="520p" | 0.2 |
| duration=3, resolution="720p" | 0.3 |
| duration=3, resolution="1080p" | 0.5 |
| duration=4, resolution="360p" | 0.1 |
| duration=4, resolution="520p" | 0.2 |
| duration=4, resolution="720p" | 0.3 |
| duration=4, resolution="1080p" | 0.6 |
| duration=5, resolution="360p" | 0.1 |
| duration=5, resolution="520p" | 0.2 |
| duration=5, resolution="720p" | 0.3 |
| duration=5, resolution="1080p" | 0.7 |
| duration=6, resolution="360p" | 0.1 |
| duration=6, resolution="520p" | 0.2 |
| duration=6, resolution="720p" | 0.3 |
| duration=6, resolution="1080p" | 0.8 |
| duration=7, resolution="360p" | 0.1 |
| duration=7, resolution="520p" | 0.2 |
| duration=7, resolution="720p" | 0.3 |
| duration=7, resolution="1080p" | 0.9 |

Formula: `(params.resolution ?? "720p") == "1080p" ? 0.20 + (params.duration ?? 4) * 0.10 : (params.resolution ?? "720p") == "720p" ? 0.30 : (params.resolution ?? "720p") == "520p" ? 0.20 : 0.10`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q2/text-to-video", "prompt": "A cinematic shot of a futuristic city at sunset, with flying cars and towering skyscrapers."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q2/text-to-video', {'prompt': 'A cinematic shot of a futuristic city at sunset, with flying cars and towering skyscrapers.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/q2/text-to-video", {
  "prompt": "A cinematic shot of a futuristic city at sunset, with flying cars and towering skyscrapers."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/q2/text-to-video", sandbase.Params{
	"prompt": "A cinematic shot of a futuristic city at sunset, with flying cars and towering skyscrapers.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bgm` | boolean |  | Whether to add background music to the video (only for 4-second videos) default `false` |
| `seed` | integer |  | Random seed for reproducibility. If None, a random seed is chosen.  |
| `prompt` | string | yes | Text prompt for video generation, max 3000 characters  |
| `duration` | integer |  | Duration of the video in seconds one of: `2`, `3`, `4`, `5`, `6`, `7`, `8`; default `4` |
| `resolution` | string |  | Output video resolution one of: `360p`, `520p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `1:1`, `9:16`; default `"16:9"` |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu Q2 text-to-video generates a 2 to 8 second clip from a text prompt at 360p to 1080p, with optional background music.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `resolution` | `360p` / `520p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `2` / `3` / `4` / `5` / `6` / `7` / `8` | 4 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `1:1` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `bgm` | boolean | false | Add background music. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Duration | 360p | 520p | 720p | 1080p |
|---|---|---|---|---|
| 2s | $0.10 | $0.20 | $0.30 | $0.40 |
| 4s (default) | $0.10 | $0.20 | $0.30 | $0.60 |
| 8s | $0.10 | $0.20 | $0.30 | $1.00 |
Failed runs are not charged.
### Prompting
- Describe subject, action, setting and camera in one or two sentences.
### Also on SandBase
Related: `vidu/q2/image-to-video/pro`, `vidu/q2/image-to-video/turbo`, `vidu/q2/reference-to-image`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/q2/text-to-video.json`](../../../../catalog/models/vidu/q2/text-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/q2/text-to-video
