# Stable Audio 3 Small SFX Base Audio Inpainting API: pricing, parameters and code examples

`stability-ai/stable-audio/3/small/sfx/base/audio-inpainting` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.0331 per call · **Modes:** async

Stable Audio 3 Small SFX Base by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the rest untouched. It runs the non-distilled base checkpoint (50 sampling steps), which is slower and costs more than the post-trained version.

## Pricing

- **$0.0331 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/3/small/sfx/base/audio-inpainting", "audio": "https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav", "mask_end_seconds": 8, "mask_start_seconds": 4, "prompt": "Glass shattering and debris falling"}'
```

**Python** ([sdk/python](../../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/3/small/sfx/base/audio-inpainting', {'audio': 'https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav', 'mask_end_seconds': 8, 'mask_start_seconds': 4, 'prompt': 'Glass shattering and debris falling'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stability-ai/stable-audio/3/small/sfx/base/audio-inpainting", {
  "audio": "https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav",
  "mask_end_seconds": 8,
  "mask_start_seconds": 4,
  "prompt": "Glass shattering and debris falling"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stability-ai/stable-audio/3/small/sfx/base/audio-inpainting", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav",
	"mask_end_seconds": 8,
	"mask_start_seconds": 4,
	"prompt": "Glass shattering and debris falling",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible outputs.  |
| `audio` | string | yes | Source audio file or URL. Only the masked region is regenerated.  |
| `prompt` | string | yes | Text description of what the masked region should become.  |
| `output_format` | string |  | Audio container format. one of: `mp3`, `wav`, `flac`, `ogg`, `opus`, `m4a`, `aac`; default `"mp3"` |
| `negative_prompt` | string |  | Qualities to avoid in the output. default `""` |
| `mask_end_seconds` | number | yes | End of the region to regenerate, in seconds (0–120). Must be greater than mask_start_seconds. range 0–120 |
| `mask_start_seconds` | number | yes | Start of the region to regenerate, in seconds (0–120). range 0–120 |

## Details

Regenerates one time range of a source clip from a prompt (mask up to 120 s) and keeps the rest. It uses the non-distilled base checkpoint (50 sampling steps).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of what the masked region should become. |
| `audio` | audio file or URL, required | — | Source audio file or URL. Only the masked region is regenerated. |
| `mask_start_seconds` | number 0–120, required | — | Start of the region to regenerate, in seconds. |
| `mask_end_seconds` | number 0–120, required | — | End of the region to regenerate; must be after `mask_start_seconds`. |
| `output_format` | `mp3` / `wav` / `flac` / `ogg` / `opus` / `m4a` / `aac` | `mp3` | Output file format. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.0331 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.0331 |
| 10 tracks | $0.331 |

Failed runs are not charged.

### Prompting

- Describe only what the masked region should contain; keep the mask short so the edges blend with the source.

### Also on SandBase

Related: `stability-ai/stable-audio/3/small/sfx/base/text-to-audio`, `stability-ai/stable-audio/3/small/sfx/base/audio-to-audio`, `stability-ai/stable-audio/3/small/sfx/base/audio-outpainting`, `stability-ai/stable-audio/3/small/sfx/audio-inpainting`.

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting.json`](../../../../../../../../catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting
