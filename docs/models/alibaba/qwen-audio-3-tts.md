# Qwen Audio 3.0 TTS Flash API: pricing, parameters and code examples

`alibaba/qwen-audio-3-tts` · audio model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.00565 per run, depending on parameters · **Modes:** async

Qwen Audio 3.0 TTS Flash by Alibaba converts text into natural speech in 10 languages with 45 preset voices. It is tuned for fast generation with explicit language control.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00565 |

Formula: `len(params.text ?? "") / 1000 * 0.05`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen-audio-3-tts", "language": "Spanish", "text": "Hola, bienvenidos a nuestra tienda. Hoy tenemos un veinte por ciento de descuento en toda la colección de verano.", "voice": "Ethan"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/qwen-audio-3-tts', {'language': 'Spanish', 'text': 'Hola, bienvenidos a nuestra tienda. Hoy tenemos un veinte por ciento de descuento en toda la colección de verano.', 'voice': 'Ethan'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/qwen-audio-3-tts", {
  "language": "Spanish",
  "text": "Hola, bienvenidos a nuestra tienda. Hoy tenemos un veinte por ciento de descuento en toda la colección de verano.",
  "voice": "Ethan"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/qwen-audio-3-tts", sandbase.Params{
	"language": "Spanish",
	"text": "Hola, bienvenidos a nuestra tienda. Hoy tenemos un veinte por ciento de descuento en toda la colección de verano.",
	"voice": "Ethan",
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
| `voice` | string |  | Preset voice. See the Qwen-TTS voice list for each voice's languages and dialects. one of: `Cherry`, `Serena`, `Ethan`, `Chelsie`, `Momo`, `Vivian`, `Moon`, `Maia`, `Kai`, `Nofish`, `Bella`, `Jennifer` …; default `"Cherry"` |
| `language` | string |  | Language of the text. `Auto` detects it; setting it explicitly improves pronunciation. one of: `Auto`, `Chinese`, `English`, `Spanish`, `Russian`, `Italian`, `French`, `Korean`, `Japanese`, `German`, `Portuguese`; default `"Auto"` |

## Details

Alibaba Qwen Audio 3.0 TTS Flash reads up to 2,000 characters of text in 10 languages with 45 preset voices.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | string | `Cherry` | Preset voice. See the schema for supported values. |
| `language` | `Auto` / `Chinese` / `English` / `Spanish` / `Russian` / `Italian` / `French` / `Korean` / `Japanese` / `German` / `Portuguese` | `Auto` | `Auto` detects the language; set it to improve pronunciation. |

### Billing

$0.05 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.01 |
| 1,000 characters | $0.05 |
| 5,000 characters | $0.25 |

Failed runs are not charged.

### Prompting

- Set `language` explicitly for short or mixed-language text.

### Also on SandBase

Related: `alibaba/qwen-3-tts/1.7b`, `alibaba/qwen-3-tts/0.6b`.

---
Machine-readable: [`catalog/models/alibaba/qwen-audio-3-tts.json`](../../../catalog/models/alibaba/qwen-audio-3-tts.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen-audio-3-tts
