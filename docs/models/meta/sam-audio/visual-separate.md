# SAM Audio Visual Separate API: pricing, parameters and code examples

`meta/sam-audio/visual-separate` · audio model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** async

SAM Audio by Meta isolates the sound of an object or person in a video, guided by an optional mask video and text description. It returns the isolated target and the residual audio as separate files.

## Pricing

- Depends on parameters (`params.reranking_candidates`, `params.video`, `usage.duration`).

Formula: `Math.ceil((usage.duration ?? media_duration(params.video) ?? 600.0) / 30.0) * (0.05 + 0.025 * ((params.reranking_candidates ?? 1) - 1))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/sam-audio/visual-separate", "prompt": "man on the left", "video": "https://static.sandbase.ai/examples/292dd70f-322b-41fd-9461-29162f6bcb60/input/9ed2656d-7461-43a2-85ee-4ea42b2fc92c.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/sam-audio/visual-separate', {'prompt': 'man on the left', 'video': 'https://static.sandbase.ai/examples/292dd70f-322b-41fd-9461-29162f6bcb60/input/9ed2656d-7461-43a2-85ee-4ea42b2fc92c.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/sam-audio/visual-separate", {
  "prompt": "man on the left",
  "video": "https://static.sandbase.ai/examples/292dd70f-322b-41fd-9461-29162f6bcb60/input/9ed2656d-7461-43a2-85ee-4ea42b2fc92c.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/sam-audio/visual-separate", sandbase.Params{
	"prompt": "man on the left",
	"video": "https://static.sandbase.ai/examples/292dd70f-322b-41fd-9461-29162f6bcb60/input/9ed2656d-7461-43a2-85ee-4ea42b2fc92c.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Video file or URL to process (MP4, MOV, etc.).  |
| `prompt` | string |  | Optional text describing the target sound or object. default `""` |
| `mask_video` | string |  | Optional mask video file or URL marking the target object (black = target, white = background).  |
| `output_format` | string |  | Output audio format. one of: `wav`, `mp3`; default `"wav"` |
| `reranking_candidates` | integer |  | Number of candidates to generate and rank (1–4). Higher improves quality but adds $0.025 per 30 s per extra candidate. default `1`; range 1–4 |

## Details

SAM Audio isolates the sound made by an object or person in a video, guided by an optional mask video and prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | Source video (MP4, MOV). |
| `prompt` | string | empty | Hint about the target, for example `man on the left`. |
| `mask_video` | video file or URL | — | Binary mask video: black is the target, white the background. |
| `reranking_candidates` | integer 1–4 | 1 | Extra candidates improve quality; each adds $0.025 per 30 s. |
| `output_format` | `wav` / `mp3` | `wav` | Output file format. |

### Output

| Field | Notes |
|---|---|
| `url` | Isolated target sound. |
| `residual_url` | Everything else (the input minus the target). |
| `duration` | Output length in seconds. |

### Billing

$0.05 per started 30 seconds of output audio, plus $0.025 per 30 seconds for each extra reranking candidate. The final charge uses the measured output length; the quote uses the video length (10 minutes if it cannot be read).

| Video | Price |
|---|---|
| 30 s, 1 candidate | $0.05 |
| 2 min, 1 candidate | $0.20 |
| 2 min, 4 candidates | $0.50 |

Failed runs are not charged.

### Prompting

- Describe the target by position or appearance, for example `woman in the red jacket`.

### Also on SandBase

Related: `meta/sam-audio/separate`, `meta/sam-audio/span-separate`.

---
Machine-readable: [`catalog/models/meta/sam-audio/visual-separate.json`](../../../../catalog/models/meta/sam-audio/visual-separate.json) · Store page: https://www.sandbase.ai/model/meta/sam-audio/visual-separate
