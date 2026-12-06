# HeyGen Voice Turbo API: pricing, parameters and code examples

`heygen/voice/turbo` · audio model · HeyGen · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.000544 per run, depending on parameters · **Modes:** async

HeyGen Voice Turbo turns text into natural, expressive speech in 39 languages with 24 public voices or an instant voice clone from a reference recording. Turbo is the faster, lower-cost tier.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.000544 |

Formula: `len(params.text ?? "") / 1000 * 0.004`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "heygen/voice/turbo", "language": "en", "reference_audio": "https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav", "text": "Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('heygen/voice/turbo', {'language': 'en', 'reference_audio': 'https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav', 'text': 'Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("heygen/voice/turbo", {
  "language": "en",
  "reference_audio": "https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav",
  "text": "Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "heygen/voice/turbo", sandbase.Params{
	"language": "en",
	"reference_audio": "https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav",
	"text": "Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to speak.  |
| `voice` | string |  | HeyGen public voice. Ignored when `reference_audio` is set. one of: `Jonah`, `Nadine`, `Tabitha`, `Soren`, `Elowen`, `Vincent`, `Jocelyn`, `Marielle`, `Corinne`, `Lucian`, `Kieran`, `Hugh` …; default `"Jonah"` |
| `language` | string |  | Language of the text. Detected from the text when omitted. It does not translate the text. one of: `ar`, `be`, `bg`, `ca`, `cs`, `da`, `de`, `el`, `en`, `es`, `fa`, `fi` … |
| `reference_audio` | string |  | Recording of a single speaker to clone instead of using a public voice, as an audio file or URL (MP3, WAV, or OGG). Only the first 3 minutes are used.  |
| `expressiveness_boost` | number |  | How expressive the delivery is. default `1`; range 0–1 |

## Details

HeyGen Voice Turbo speaks up to 5,000 characters of text in 39 languages with 24 public voices or an instant clone of a single-speaker reference recording, and returns a 44.1 kHz WAV file. Turbo is the fast, low-cost tier.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | string | `Jonah` | Public voice; ignored when `reference_audio` is set. See the schema for supported values. |
| `reference_audio` | audio file or URL | — | Single-speaker clip (MP3/WAV/OGG) to clone; first 3 minutes used. |
| `language` | string | — | Language code; detected from the text when omitted. See the schema for supported values. |
| `expressiveness_boost` | number 0–1 | 1 | 0 = flat, 1 = most expressive. |

### Billing

$0.004 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.0008 |
| 1,000 characters | $0.004 |
| 5,000 characters | $0.02 |

Failed runs are not charged.

### Prompting

- Use punctuation to guide phrasing; give a clean, single-speaker clip for cloning.

### Also on SandBase

Related: `heygen/voice`, `heygen/avatar6/image-to-video`.

---
Machine-readable: [`catalog/models/heygen/voice/turbo.json`](../../../../catalog/models/heygen/voice/turbo.json) · Store page: https://www.sandbase.ai/model/heygen/voice/turbo
