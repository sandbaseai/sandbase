# Inworld TTS 1.5 Max API: pricing, parameters and code examples

`inworld/tts-1.5-max` · audio model · Inworld · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.00273 per run, depending on parameters · **Modes:** async

Inworld TTS 1.5 Max converts text into natural, expressive speech with 113 preset voices across 15 languages, including English, Chinese, Japanese, Korean, and major European languages.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00273 |

Formula: `len(params.text ?? "") / 1000 * 0.07`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inworld/tts-1.5-max", "text": "Hello! This is a demo of Inworld'\''s TTS."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inworld/tts-1.5-max', {'text': "Hello! This is a demo of Inworld's TTS."})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inworld/tts-1.5-max", {
  "text": "Hello! This is a demo of Inworld's TTS."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inworld/tts-1.5-max", sandbase.Params{
	"text": "Hello! This is a demo of Inworld's TTS.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to synthesize into speech (up to 2,000 characters).  |
| `voice` | string |  | Preset voice. The suffix is the voice's language. one of: `Loretta (en)`, `Darlene (en)`, `Marlene (en)`, `Hank (en)`, `Evelyn (en)`, `Celeste (en)`, `Pippa (en)`, `Tessa (en)`, `Liam (en)`, `Callum (en)`, `Hamish (en)`, `Abby (en)` …; default `"Craig (en)"` |
| `sample_rate` | integer |  | Sample rate of the output audio in Hz. one of: `8000`, `16000`, `24000`, `32000`, `40000`, `48000`; default `48000` |

## Details

Inworld TTS 1.5 Max reads up to 2,000 characters of text with 113 preset voices in 15 languages.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | string | `Craig (en)` | Preset voice; the suffix is its language. See the schema for supported values. |
| `sample_rate` | 8000 / 16000 / 24000 / 32000 / 40000 / 48000 | 48000 | Output sample rate in Hz. |

### Billing

$0.07 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.014 |
| 1,000 characters | $0.07 |
| 5,000 characters | $0.35 |

Failed runs are not charged.

### Prompting

- Pick a voice whose language suffix matches the text.

---
Machine-readable: [`catalog/models/inworld/tts-1.5-max.json`](../../../catalog/models/inworld/tts-1.5-max.json) · Store page: https://www.sandbase.ai/model/inworld/tts-1.5-max
