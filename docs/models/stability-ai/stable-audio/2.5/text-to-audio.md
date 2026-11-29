# Stable Audio 2.5 Text to Audio API: pricing, parameters and code examples

`stability-ai/stable-audio/2.5/text-to-audio` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** async

Stable Audio 2.5 by Stability AI generates music, ambience and sound effects up to 190 seconds from a text prompt.

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/2.5/text-to-audio", "duration": 30, "prompt": "A beautiful piano arpeggio grows into a grand orchestral climax"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/2.5/text-to-audio', {'duration': 30, 'prompt': 'A beautiful piano arpeggio grows into a grand orchestral climax'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stability-ai/stable-audio/2.5/text-to-audio", {
  "duration": 30,
  "prompt": "A beautiful piano arpeggio grows into a grand orchestral climax"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stability-ai/stable-audio/2.5/text-to-audio", sandbase.Params{
	"duration": 30,
	"prompt": "A beautiful piano arpeggio grows into a grand orchestral climax",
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
| `duration` | integer |  | Length of the generated audio in seconds (1–190). default `190`; range 1–190 |

## Details

Generates music, ambience, and sound effects up to 190 seconds from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of the audio to generate. |
| `duration` | integer 1–190 | 190 | Length of the generated audio in seconds (1–190). |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.20 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.20 |
| 10 tracks | $2.00 |

Failed runs are not charged.

### Prompting

- Name genre, instruments, tempo, and mood.

### Also on SandBase

Related: `stability-ai/stable-audio/2.5/audio-to-audio`, `stability-ai/stable-audio/2.5/inpaint`, `stability-ai/stable-audio/3/medium/text-to-audio`.

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/2.5/text-to-audio.json`](../../../../../catalog/models/stability-ai/stable-audio/2.5/text-to-audio.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/2.5/text-to-audio
