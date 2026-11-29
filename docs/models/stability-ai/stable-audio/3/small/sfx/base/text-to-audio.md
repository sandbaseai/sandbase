# Stable Audio 3 Small SFX Base Text to Audio API: pricing, parameters and code examples

`stability-ai/stable-audio/3/small/sfx/base/text-to-audio` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.0283 per call · **Modes:** async

Stable Audio 3 Small SFX Base by Stability AI generates sound effects and short sound design up to 2 minutes from a text prompt. It runs the non-distilled base checkpoint (50 sampling steps), which is slower and costs more than the post-trained version.

## Pricing

- **$0.0283 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/3/small/sfx/base/text-to-audio", "prompt": "An anthemic Pop Rock instrumental that fills your head with nostalgic thoughtfulness"}'
```

**Python** ([sdk/python](../../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/3/small/sfx/base/text-to-audio', {'prompt': 'An anthemic Pop Rock instrumental that fills your head with nostalgic thoughtfulness'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stability-ai/stable-audio/3/small/sfx/base/text-to-audio", {
  "prompt": "An anthemic Pop Rock instrumental that fills your head with nostalgic thoughtfulness"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stability-ai/stable-audio/3/small/sfx/base/text-to-audio", sandbase.Params{
	"prompt": "An anthemic Pop Rock instrumental that fills your head with nostalgic thoughtfulness",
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
| `prompt` | string | yes | Text description of the audio to generate.  |
| `duration` | integer |  | Length of the generated audio in seconds (1–120). default `30`; range 1–120 |
| `output_format` | string |  | Audio container format. one of: `mp3`, `wav`, `flac`, `ogg`, `opus`, `m4a`, `aac`; default `"mp3"` |
| `negative_prompt` | string |  | Qualities to avoid in the output. default `""` |

## Details

Generates sound effects and short sound design up to 2 minutes (120 s) from a text prompt. It uses the non-distilled base checkpoint (50 sampling steps).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of the audio to generate. |
| `duration` | integer 1–120 | 30 | Length of the generated audio in seconds (1–120). |
| `output_format` | `mp3` / `wav` / `flac` / `ogg` / `opus` / `m4a` / `aac` | `mp3` | Output file format. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.0283 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.0283 |
| 10 tracks | $0.283 |

Failed runs are not charged.

### Prompting

- Describe the source, action, and space (e.g. "heavy wooden door creaks open in a stone hall").

### Also on SandBase

Related: `stability-ai/stable-audio/3/small/sfx/base/audio-to-audio`, `stability-ai/stable-audio/3/small/sfx/base/audio-inpainting`, `stability-ai/stable-audio/3/small/sfx/base/audio-outpainting`, `stability-ai/stable-audio/3/small/sfx/text-to-audio`.

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/3/small/sfx/base/text-to-audio.json`](../../../../../../../../catalog/models/stability-ai/stable-audio/3/small/sfx/base/text-to-audio.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/3/small/sfx/base/text-to-audio
