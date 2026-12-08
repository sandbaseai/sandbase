# Grok Imagine Video Text to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/text-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.357 per call · **Modes:** async

Grok Imagine Video by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural motion, camera control, and optional audio generation.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.357**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/text-to-video", "aspect_ratio": "16:9", "duration": 6, "prompt": "A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/text-to-video', {'aspect_ratio': '16:9', 'duration': 6, 'prompt': 'A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/text-to-video", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "prompt": "A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/text-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 6,
	"prompt": "A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in",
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
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `4:3`, `3:2`, `1:1`, `2:3`, `3:4`, `9:16`; default `"16:9"` |

## Details

Grok Imagine Video turns a prompt into a 1–15 second clip with native audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 6 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `4:3` / `3:2` / `1:1` / `2:3` / `3:4` / `9:16` | `16:9` | Output frame shape. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). $0.05 per output second at 480p and $0.07 at 720p (default).

| Output | 480p | 720p |
|---|---|---|
| 6s (default) | $0.30 | $0.42 |
| 10s | $0.50 | $0.70 |
| 15s | $0.75 | $1.05 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video](/models/x-ai/grok-imagine-video) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/text-to-video.json`](../../../../catalog/models/x-ai/grok-imagine-video/text-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/text-to-video
