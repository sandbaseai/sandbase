# Sonilo 1.1 Text to Sound Effects API: pricing, parameters and code examples

`sonilo/1.1/text-to-sound-effects` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0018 to $0.324 per run, depending on parameters · **Modes:** async

Sonilo 1.1 Text to Sound Effects generates a sound effect or ambience from 0.5 to 180 seconds long from a text description, in AAC, MP3, WAV, or FLAC.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=0.5 | 0.0018 |
| duration=8 | 0.0144 |
| duration=180 | 0.324 |

Formula: `Math.ceil(params.duration ?? 8.0) * 0.0018`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/text-to-sound-effects", "prompt": "Heavy rain on a tin roof with distant rolling thunder"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/text-to-sound-effects', {'prompt': 'Heavy rain on a tin roof with distant rolling thunder'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sonilo/1.1/text-to-sound-effects", {
  "prompt": "Heavy rain on a tin roof with distant rolling thunder"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sonilo/1.1/text-to-sound-effects", sandbase.Params{
	"prompt": "Heavy rain on a tin roof with distant rolling thunder",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Describe the sound you want to create.  |
| `duration` | number |  | Length of the audio in seconds (0.5–180). default `8`; range 0.5–180 |
| `output_format` | string |  | Audio file format. one of: `wav`, `mp3`, `aac`, `flac`; default `"aac"` |

## Details

Sonilo 1.1 Text to Sound Effects generates a sound effect or ambience from 0.5 to 180 seconds from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | The sound, its source, and the space it is in. |
| `duration` | number 0.5–180 | 8 | Length in seconds. |
| `output_format` | `wav` / `mp3` / `aac` / `flac` | `aac` | Output file format. |

### Billing

$0.0018 per started second of requested duration.

| Length | Price |
|---|---|
| 8 s | $0.0144 |
| 30 s | $0.054 |
| 180 s | $0.324 |

Failed runs are not charged.

### Prompting

- Name the source and the space, e.g. "rain on a tin roof, distant thunder".

### Also on SandBase

Related: `sonilo/1.1/text-to-music`, `sonilo/1.1/video-to-music`, `sonilo/1.1/video-to-sound-effects`.

---
Machine-readable: [`catalog/models/sonilo/1.1/text-to-sound-effects.json`](../../../../catalog/models/sonilo/1.1/text-to-sound-effects.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/text-to-sound-effects
