# CassetteAI Sound Effects Generator API: pricing, parameters and code examples

`cassetteai/sound-effects-generator` · audio model · CassetteAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** async

CassetteAI Sound Effects Generator creates realistic sound effects from a text prompt, up to 30 seconds long, in about a second.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cassetteai/sound-effects-generator", "duration": 10, "prompt": "dog barking in the rain"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cassetteai/sound-effects-generator', {'duration': 10, 'prompt': 'dog barking in the rain'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cassetteai/sound-effects-generator", {
  "duration": 10,
  "prompt": "dog barking in the rain"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cassetteai/sound-effects-generator", sandbase.Params{
	"duration": 10,
	"prompt": "dog barking in the rain",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | The prompt to generate the sound effect from.  |
| `duration` | integer |  | Length of the generated sound effect in seconds (1–30). default `10`; range 1–30 |

## Details

CassetteAI Sound Effects Generator creates realistic sound effects up to 30 seconds long from a prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Sound to generate. |
| `duration` | integer 1–30 | 10 | Length in seconds. |

### Billing

$0.01 per generation, whatever the duration.

| Request | Price |
|---|---|
| One sound | $0.01 |
| 10 sounds | $0.10 |

Failed runs are not charged.

### Prompting

- Name the source and the setting, for example `glass shattering on a tile floor`.

### Also on SandBase

Related: `cassetteai/music-generator`.

---
Machine-readable: [`catalog/models/cassetteai/sound-effects-generator.json`](../../../catalog/models/cassetteai/sound-effects-generator.json) · Store page: https://www.sandbase.ai/model/cassetteai/sound-effects-generator
