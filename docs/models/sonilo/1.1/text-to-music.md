# Sonilo 1.1 Text to Music API: pricing, parameters and code examples

`sonilo/1.1/text-to-music` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.025 to $1.5 per run, depending on parameters · **Modes:** async

Sonilo 1.1 Text to Music generates an instrumental music track up to 10 minutes long from a text description of style, mood, and instruments.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=1 | 0.025 |
| duration=90 | 0.225 |
| duration=600 | 1.5 |

Formula: `Math.max(10.0, (params.duration ?? 90.0)) * 0.0025`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/text-to-music", "duration": 30, "prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/text-to-music', {'duration': 30, 'prompt': 'A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sonilo/1.1/text-to-music", {
  "duration": 30,
  "prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sonilo/1.1/text-to-music", sandbase.Params{
	"duration": 30,
	"prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Description of the music to generate: style, mood, instruments.  |
| `duration` | integer |  | Length of the track in seconds (1–600). Tracks shorter than 10 seconds are billed as 10 seconds. default `90`; range 1–600 |

## Details

Sonilo 1.1 Text to Music generates a music track up to 10 minutes from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Style, mood, instruments. |
| `duration` | integer 1–600 | 90 | Track length in seconds. |

### Billing

$0.0025 per second of requested duration, with a 10-second minimum.

| Length | Price |
|---|---|
| 5 s | $0.025 |
| 90 s | $0.225 |
| 600 s | $1.50 |

Failed runs are not charged.

### Prompting

- List genre, mood, and lead instruments in one sentence.

### Also on SandBase

Related: `sonilo/1.1/text-to-sound-effects`, `sonilo/1.1/video-to-music`, `sonilo/1.1/video-to-sound-effects`.

---
Machine-readable: [`catalog/models/sonilo/1.1/text-to-music.json`](../../../../catalog/models/sonilo/1.1/text-to-music.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/text-to-music
