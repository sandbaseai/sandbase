# Grok Imagine Video Extend API: pricing, parameters and code examples

`x-ai/grok-imagine-video/video-extend` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.425 per call · **Modes:** async

Grok Imagine Video Extend is xAI's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style changes to object manipulation and scene modification.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.425**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/video-extend", "duration": 6, "prompt": "The whale dives back under, its tail lifts high out of the water and slips down, the boat rocks on the waves", "video": "https://static.sandbase.ai/examples/14f1c2f8-53b1-4ea6-be2b-1a6fe21f5a46/input/9935fa20-0678-4e27-a75d-c8ed204f38d9.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/video-extend', {'duration': 6, 'prompt': 'The whale dives back under, its tail lifts high out of the water and slips down, the boat rocks on the waves', 'video': 'https://static.sandbase.ai/examples/14f1c2f8-53b1-4ea6-be2b-1a6fe21f5a46/input/9935fa20-0678-4e27-a75d-c8ed204f38d9.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/video-extend", {
  "duration": 6,
  "prompt": "The whale dives back under, its tail lifts high out of the water and slips down, the boat rocks on the waves",
  "video": "https://static.sandbase.ai/examples/14f1c2f8-53b1-4ea6-be2b-1a6fe21f5a46/input/9935fa20-0678-4e27-a75d-c8ed204f38d9.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/video-extend", sandbase.Params{
	"duration": 6,
	"prompt": "The whale dives back under, its tail lifts high out of the water and slips down, the boat rocks on the waves",
	"video": "https://static.sandbase.ai/examples/14f1c2f8-53b1-4ea6-be2b-1a6fe21f5a46/input/9935fa20-0678-4e27-a75d-c8ed204f38d9.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | URL of the source video to extend. Must be MP4 format (H.264, H.265, or AV1 codec), 2-15 seconds long.  |
| `prompt` | string | yes | Text description of what should happen next in the video.  |
| `duration` | integer |  | Length of the extension in seconds. default `6`; range 2–10 |

## Details

Grok Imagine Video extend: continue a clip with 2–10 seconds of new footage.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `video` | video URL, required | — | Source clip. |
| `duration` | integer 2–10 | 6 | Output length in seconds. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). Per new second: $0.05 for a 480p source and $0.07 for a 720p source, plus $0.01 per second of the source video. The output is the full extended video. The quote before submission assumes a 720p source.

| Extension, 8s source | 480p source | 720p source |
|---|---|---|
| 2s | $0.18 | $0.22 |
| 6s (default) | $0.38 | $0.50 |
| 10s | $0.58 | $0.78 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video](/models/x-ai/grok-imagine-video) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/video-extend.json`](../../../../catalog/models/x-ai/grok-imagine-video/video-extend.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/video-extend
