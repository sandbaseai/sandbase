# Mirelo SFX 2.0 Text to Audio API: pricing, parameters and code examples

`mirelo/sfx2.0/text-to-audio` · audio model · Mirelo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0015 to $9 per run, depending on parameters · **Modes:** async

Mirelo SFX 2.0 generates sound effects and ambience from a text description, up to 600 seconds long. A negative prompt keeps unwanted sounds such as music or voices out of the result.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=0.1 | 0.0015 |
| duration=30 | 0.45 |
| duration=600 | 9 |

Formula: `(params.duration ?? 30.0) * 0.015`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mirelo/sfx2.0/text-to-audio", "duration": 10, "negative_prompt": "music, voices", "prompt": "Heavy rain on a metal roof with distant thunder"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mirelo/sfx2.0/text-to-audio', {'duration': 10, 'negative_prompt': 'music, voices', 'prompt': 'Heavy rain on a metal roof with distant thunder'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mirelo/sfx2.0/text-to-audio", {
  "duration": 10,
  "negative_prompt": "music, voices",
  "prompt": "Heavy rain on a metal roof with distant thunder"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mirelo/sfx2.0/text-to-audio", sandbase.Params{
	"duration": 10,
	"negative_prompt": "music, voices",
	"prompt": "Heavy rain on a metal roof with distant thunder",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Seed for reproducible outputs. -1 or omitted is random. range -1– |
| `prompt` | string | yes | What the sound effect should sound like (1–2,000 characters).  |
| `duration` | number |  | Seconds of sound to generate (0.1–600). default `30`; range 0.1–600 |
| `output_format` | string |  | Audio format of the returned file. one of: `wav`, `mp3`, `aac`, `flac`; default `"wav"` |
| `negative_prompt` | string |  | Sounds to keep out of the result (up to 1,000 characters).  |

## Details

Mirelo SFX 2.0 generates sound effects and ambience from text, from 0.1 to 600 seconds long.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Sound to generate, up to 2,000 characters. |
| `duration` | number 0.1–600 | 30 | Length in seconds; sets the price. |
| `negative_prompt` | string | — | Sounds to keep out. |
| `output_format` | `wav` / `mp3` / `aac` / `flac` | `wav` | Output file format. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.015 per second of requested audio, one file per request.

| Length | Price |
|---|---|
| 5 s | $0.075 |
| 30 s (default) | $0.45 |
| 120 s | $1.80 |

Failed runs are not charged.

### Prompting

- Name the sound source, material, space and how it changes over time.
- Use `negative_prompt` to keep out music or voices.

### Also on SandBase

Related: `mirelo/sfx2.0/video-to-audio`.

---
Machine-readable: [`catalog/models/mirelo/sfx2.0/text-to-audio.json`](../../../../catalog/models/mirelo/sfx2.0/text-to-audio.json) · Store page: https://www.sandbase.ai/model/mirelo/sfx2.0/text-to-audio
