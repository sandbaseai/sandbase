# Chatterbox Multilingual Text to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox/text-to-speech/multilingual` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.002125 per run, depending on parameters · **Modes:** async

Chatterbox Multilingual by Resemble AI speaks short text in 23 languages with a default voice per language or a cloned voice from a reference clip, plus an expressiveness control.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.002125 |

Formula: `len(params.text ?? "") / 1000 * 0.025`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox/text-to-speech/multilingual", "language": "english", "text": "Last month, we reached a new milestone with two billion views on our YouTube channel."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox/text-to-speech/multilingual', {'language': 'english', 'text': 'Last month, we reached a new milestone with two billion views on our YouTube channel.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resemble-ai/chatterbox/text-to-speech/multilingual", {
  "language": "english",
  "text": "Last month, we reached a new milestone with two billion views on our YouTube channel."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resemble-ai/chatterbox/text-to-speech/multilingual", sandbase.Params{
	"language": "english",
	"text": "Last month, we reached a new milestone with two billion views on our YouTube channel.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible results. Omit for a random seed.  |
| `text` | string | yes | The text to convert to speech (up to 300 characters).  |
| `language` | string |  | Language of the text; selects the default voice for that language. Ignored when `reference_audio` is set. one of: `english`, `arabic`, `danish`, `german`, `greek`, `spanish`, `finnish`, `french`, `hebrew`, `hindi`, `italian`, `japanese` …; default `"english"` |
| `exaggeration` | number |  | Expressiveness and emotional intensity. 0.5 is neutral; extreme values may be unstable. default `0.5`; range 0.25–2 |
| `reference_audio` | string |  | Optional reference voice as an audio file or URL. When set, it replaces the default language voice; set `reference_audio_language` to the language of the text.  |
| `reference_audio_language` | string |  | Language to synthesize when `reference_audio` is set. Ignored otherwise. one of: `english`, `arabic`, `danish`, `german`, `greek`, `spanish`, `finnish`, `french`, `hebrew`, `hindi`, `italian`, `japanese` … |

## Details

Resemble AI Chatterbox Multilingual speaks up to 300 characters of text in 23 languages, with a default voice per language or a voice cloned from a reference clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `language` | string | `english` | Text language and default voice; ignored when `reference_audio` is set. See the schema for supported values. |
| `reference_audio` | audio file or URL | — | Voice to clone; replaces the default language voice. |
| `reference_audio_language` | string | — | Language to speak when `reference_audio` is set. See the schema for supported values. |
| `exaggeration` | number 0.25–2 | 0.5 | 0.5 is neutral; higher is more expressive. |
| `seed` | integer | — | Fix it to reproduce a result. |

### Billing

$0.025 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 100 characters | $0.0025 |
| 300 characters | $0.0075 |

Failed runs are not charged.

### Prompting

- Write the text in the target language; the language setting does not translate.

### Also on SandBase

Related: `resemble-ai/chatterbox/text-to-speech`, `resemble-ai/chatterbox-hd/text-to-speech`.

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox/text-to-speech/multilingual.json`](../../../../../catalog/models/resemble-ai/chatterbox/text-to-speech/multilingual.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox/text-to-speech/multilingual
