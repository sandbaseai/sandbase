# Grok Imagine Video Edit API: pricing, parameters and code examples

`x-ai/grok-imagine-video/video-edit` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.34 per call · **Modes:** async

Grok Imagine Video Edit is xAI's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style changes to object manipulation and scene modification.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.34**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/video-edit", "prompt": "Turn the video into a moving oil painting with thick visible brush strokes, keep the motion the same", "resolution": "auto", "video": "https://static.sandbase.ai/examples/413b3781-e81f-4748-83d8-0fd04fa55945/input/e901c466-f9a5-4805-b5fc-4bf5b04951ac.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/video-edit', {'prompt': 'Turn the video into a moving oil painting with thick visible brush strokes, keep the motion the same', 'resolution': 'auto', 'video': 'https://static.sandbase.ai/examples/413b3781-e81f-4748-83d8-0fd04fa55945/input/e901c466-f9a5-4805-b5fc-4bf5b04951ac.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-imagine-video/video-edit", {
  "prompt": "Turn the video into a moving oil painting with thick visible brush strokes, keep the motion the same",
  "resolution": "auto",
  "video": "https://static.sandbase.ai/examples/413b3781-e81f-4748-83d8-0fd04fa55945/input/e901c466-f9a5-4805-b5fc-4bf5b04951ac.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-imagine-video/video-edit", sandbase.Params{
	"prompt": "Turn the video into a moving oil painting with thick visible brush strokes, keep the motion the same",
	"resolution": "auto",
	"video": "https://static.sandbase.ai/examples/413b3781-e81f-4748-83d8-0fd04fa55945/input/e901c466-f9a5-4805-b5fc-4bf5b04951ac.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | URL of the input video to edit. The video will be resized to a maximum area of 854x480 pixels and truncated to 8 seconds.  |
| `prompt` | string | yes | Text description of the desired edit.  |
| `resolution` | string |  | Resolution of the output video. one of: `auto`, `480p`, `720p`; default `"auto"` |

## Details

Grok Imagine Video edit: change an existing clip with an instruction while keeping its motion.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `video` | video URL, required | — | Source clip. |
| `resolution` | `auto` / `480p` / `720p` | `auto` | Ignored: the output keeps the source resolution. |

### Billing

On the SandBase API (`/v1/run`) you pay 85% of the prices below (15% off xAI's price). $0.06 per second for a 480p source and $0.08 for a 720p source; the output keeps the source length and resolution. The quote before submission assumes 5 seconds at 720p.

| Source | 480p | 720p |
|---|---|---|
| 3s | $0.18 | $0.24 |
| 5s | $0.30 | $0.40 |
| 8s | $0.48 | $0.64 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video](/models/x-ai/grok-imagine-video) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/video-edit.json`](../../../../catalog/models/x-ai/grok-imagine-video/video-edit.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/video-edit
