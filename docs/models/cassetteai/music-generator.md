# CassetteAI Music Generator API: pricing, parameters and code examples

`cassetteai/music-generator` · audio model · CassetteAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.003333 to $0.06 per run, depending on parameters · **Modes:** async

CassetteAI Music Generator creates instrumental music from a text prompt as 44.1 kHz stereo audio, from 10 seconds to 3 minutes long. A 30-second sample is ready in about 2 seconds.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=10 | 0.003333 |
| duration=30 | 0.01 |
| duration=180 | 0.06 |

Formula: `(params.duration ?? 30.0) / 60.0 * 0.02`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cassetteai/music-generator", "duration": 30, "prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cassetteai/music-generator', {'duration': 30, 'prompt': 'Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cassetteai/music-generator", {
  "duration": 30,
  "prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cassetteai/music-generator", sandbase.Params{
	"duration": 30,
	"prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | The prompt to generate music from. Genre, instruments, key and tempo work well.  |
| `duration` | integer |  | Length of the generated music in seconds (10–180). default `30`; range 10–180 |

## Details

CassetteAI Music Generator creates 44.1 kHz stereo music from a prompt, 10 seconds to 3 minutes long, in seconds.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Music description. |
| `duration` | integer 10–180 | 30 | Length in seconds; sets the price. |

### Billing

$0.02 per minute of generated music, prorated by `duration`.

| Length | Price |
|---|---|
| 30 s (default) | $0.01 |
| 1 min | $0.02 |
| 3 min | $0.06 |

Failed runs are not charged.

### Prompting

- Name genre, instruments, mood, key and tempo (BPM).

### Also on SandBase

Related: `cassetteai/sound-effects-generator`.

---
Machine-readable: [`catalog/models/cassetteai/music-generator.json`](../../../catalog/models/cassetteai/music-generator.json) · Store page: https://www.sandbase.ai/model/cassetteai/music-generator
