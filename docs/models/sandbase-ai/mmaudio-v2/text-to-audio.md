# MMAudio V2 Text to Audio API: pricing, parameters and code examples

`sandbase-ai/mmaudio-v2/text-to-audio` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.001 to $0.03 per run, depending on parameters · **Modes:** async

MMAudio V2 generates sound effects and ambient audio from a text prompt, up to 30 seconds long. A negative prompt steers the result away from unwanted sounds.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=1 | 0.001 |
| duration=8 | 0.008 |
| duration=30 | 0.03 |

Formula: `(params.duration ?? 8.0) * 0.001`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/mmaudio-v2/text-to-audio", "prompt": "Indian holy music"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/mmaudio-v2/text-to-audio', {'prompt': 'Indian holy music'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/mmaudio-v2/text-to-audio", {
  "prompt": "Indian holy music"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/mmaudio-v2/text-to-audio", sandbase.Params{
	"prompt": "Indian holy music",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible outputs (0–65535). Omit for a random seed. range 0–65535 |
| `prompt` | string | yes | The prompt to generate the audio for.  |
| `duration` | number |  | Length of the generated audio in seconds (1–30). default `8`; range 1–30 |
| `negative_prompt` | string |  | Sounds to avoid in the generated audio. default `""` |

## Details

MMAudio V2 generates sound effects and ambience from a text prompt, 1 to 30 seconds long.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Sound to generate. |
| `duration` | number 1–30 | 8 | Length in seconds; sets the price. |
| `negative_prompt` | string | empty | What to avoid. |
| `seed` | integer 0–65535 | random | Fix it to compare prompt changes. |

### Billing

$0.001 per second of generated audio.

| Length | Price |
|---|---|
| 8 s (default) | $0.008 |
| 30 s | $0.03 |

Failed runs are not charged.

### Prompting

- Describe the sound source and setting in a short phrase.

---
Machine-readable: [`catalog/models/sandbase-ai/mmaudio-v2/text-to-audio.json`](../../../../catalog/models/sandbase-ai/mmaudio-v2/text-to-audio.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/mmaudio-v2/text-to-audio
