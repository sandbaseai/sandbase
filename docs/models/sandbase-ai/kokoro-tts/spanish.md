# Kokoro TTS Spanish API: pricing, parameters and code examples

`sandbase-ai/kokoro-tts/spanish` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.00172 per run, depending on parameters · **Modes:** async

Kokoro TTS Spanish is a lightweight, fast text-to-speech model that reads Spanish text with natural intonation using 3 preset voices and adjustable speed.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00172 |

Formula: `len(params.text ?? "") / 1000 * 0.02`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/kokoro-tts/spanish", "text": "La vida es un viaje, no un destino. Disfruta cada momento y sigue adelante con pasión.", "voice": "ef_dora"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/kokoro-tts/spanish', {'text': 'La vida es un viaje, no un destino. Disfruta cada momento y sigue adelante con pasión.', 'voice': 'ef_dora'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/kokoro-tts/spanish", {
  "text": "La vida es un viaje, no un destino. Disfruta cada momento y sigue adelante con pasión.",
  "voice": "ef_dora"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/kokoro-tts/spanish", sandbase.Params{
	"text": "La vida es un viaje, no un destino. Disfruta cada momento y sigue adelante con pasión.",
	"voice": "ef_dora",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to convert to speech.  |
| `speed` | number |  | Speed of the generated audio. 1.0 is normal speed. default `1`; range 0.1–5 |
| `voice` | string |  | Voice ID for the desired voice. one of: `ef_dora`, `em_alex`, `em_santa`; default `"ef_dora"` |

## Details

Kokoro TTS Spanish is a lightweight 82M-parameter model that reads Spanish text quickly with 3 preset voices and adjustable speed.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | `ef_dora` / `em_alex` / `em_santa` | `ef_dora` | Preset voice (f = female, m = male). |
| `speed` | number 0.1–5 | 1 | 0.1–5× speaking rate. |

### Billing

$0.02 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.004 |
| 1,000 characters | $0.02 |
| 5,000 characters | $0.10 |

Failed runs are not charged.

### Prompting

- Use punctuation to control pauses; spell out numbers for exact pronunciation.

### Also on SandBase

Related: `sandbase-ai/kokoro-tts`, `sandbase-ai/kokoro-tts/british-english`, `sandbase-ai/kokoro-tts/brazilian-portuguese`, `sandbase-ai/kokoro-tts/french`.

---
Machine-readable: [`catalog/models/sandbase-ai/kokoro-tts/spanish.json`](../../../../catalog/models/sandbase-ai/kokoro-tts/spanish.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/kokoro-tts/spanish
