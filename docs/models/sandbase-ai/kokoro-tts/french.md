# Kokoro TTS French API: pricing, parameters and code examples

`sandbase-ai/kokoro-tts/french` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.00158 per run, depending on parameters · **Modes:** async

Kokoro TTS French is a lightweight, fast text-to-speech model that reads French text with natural intonation using 1 preset voice and adjustable speed.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00158 |

Formula: `len(params.text ?? "") / 1000 * 0.02`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/kokoro-tts/french", "text": "La seule limite à nos réalisations de demain, ce sont nos doutes d’aujourd’hui.", "voice": "ff_siwis"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/kokoro-tts/french', {'text': 'La seule limite à nos réalisations de demain, ce sont nos doutes d’aujourd’hui.', 'voice': 'ff_siwis'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/kokoro-tts/french", {
  "text": "La seule limite à nos réalisations de demain, ce sont nos doutes d’aujourd’hui.",
  "voice": "ff_siwis"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/kokoro-tts/french", sandbase.Params{
	"text": "La seule limite à nos réalisations de demain, ce sont nos doutes d’aujourd’hui.",
	"voice": "ff_siwis",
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
| `voice` | string |  | Voice ID for the desired voice. one of: `ff_siwis`; default `"ff_siwis"` |

## Details

Kokoro TTS French is a lightweight 82M-parameter model that reads French text quickly with 1 preset voice and adjustable speed.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | `ff_siwis` | `ff_siwis` | Preset voice. |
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

Related: `sandbase-ai/kokoro-tts`, `sandbase-ai/kokoro-tts/british-english`, `sandbase-ai/kokoro-tts/brazilian-portuguese`, `sandbase-ai/kokoro-tts/hindi`.

---
Machine-readable: [`catalog/models/sandbase-ai/kokoro-tts/french.json`](../../../../catalog/models/sandbase-ai/kokoro-tts/french.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/kokoro-tts/french
