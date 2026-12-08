# Grok Imagine Video 1.5 Text to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/1.5/text-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.714 per call · **Modes:** async

Grok Imagine Video 1.5 by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural motion, camera control, and optional audio generation.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.714**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/1.5/text-to-video", "aspect_ratio": "16:9", "duration": 6, "prompt": "Close-up in a Paris chocolate workshop: a French chocolatier with a grey moustache pours glossy tempered dark chocolate over a marble slab and spreads it with a palette knife, soft clinks and a warm hum, shallow depth of field", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/1.5/text-to-video', {'aspect_ratio': '16:9', 'duration': 6, 'prompt': 'Close-up in a Paris chocolate workshop: a French chocolatier with a grey moustache pours glossy tempered dark chocolate over a marble slab and spreads it with a palette knife, soft clinks and a warm hum, shallow depth of field', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/1.5/text-to-video", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "prompt": "Close-up in a Paris chocolate workshop: a French chocolatier with a grey moustache pours glossy tempered dark chocolate over a marble slab and spreads it with a palette knife, soft clinks and a warm hum, shallow depth of field",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/1.5/text-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 6,
	"prompt": "Close-up in a Paris chocolate workshop: a French chocolatier with a grey moustache pours glossy tempered dark chocolate over a marble slab and spreads it with a palette knife, soft clinks and a warm hum, shallow depth of field",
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
| `prompt` | string | yes | Text description of the desired video.  |
| `duration` | integer |  | Video duration in seconds. default `6`; range 1–15 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |

## Details

Grok Imagine Video 1.5 turns a prompt into a 1–15 second clip with native audio, up to 1080p.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output frame shape. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 6 | Output length in seconds. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). Per output second: $0.08 at 480p, $0.14 at 720p, $0.25 at 1080p.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 6s (default) | $0.48 | $0.84 | $1.50 |
| 10s | $0.80 | $1.40 | $2.50 |
| 15s | $1.20 | $2.10 | $3.75 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video 1.5](/models/x-ai/grok-imagine-video-1.5) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video-1.5`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/1.5/text-to-video.json`](../../../../../catalog/models/x-ai/grok-imagine-video/1.5/text-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/1.5/text-to-video
