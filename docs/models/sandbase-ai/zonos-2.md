# Zonos 2 API: pricing, parameters and code examples

`sandbase-ai/zonos-2` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** async

Zonos 2 by Zyphra clones a voice from a short reference clip and speaks new text in that voice across many languages, with a switch between closer voice match and more expressive delivery.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `Math.max(1.0, Math.ceil((usage.duration ?? 60.0) / 60.0)) * 0.01`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/zonos-2", "clean_speaker_background": true, "language": "fr_fr", "reference_audio": "https://static.sandbase.ai/examples/8d42f524-895d-4bf1-828b-65dbe5e9cee9/input/1fece1c7-113c-4c57-a298-b44ae228507f.mp3", "text": "Bonjour à tous, merci de votre patience. La réunion va commencer dans un instant."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/zonos-2', {'clean_speaker_background': True, 'language': 'fr_fr', 'reference_audio': 'https://static.sandbase.ai/examples/8d42f524-895d-4bf1-828b-65dbe5e9cee9/input/1fece1c7-113c-4c57-a298-b44ae228507f.mp3', 'text': 'Bonjour à tous, merci de votre patience. La réunion va commencer dans un instant.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/zonos-2", {
  "clean_speaker_background": true,
  "language": "fr_fr",
  "reference_audio": "https://static.sandbase.ai/examples/8d42f524-895d-4bf1-828b-65dbe5e9cee9/input/1fece1c7-113c-4c57-a298-b44ae228507f.mp3",
  "text": "Bonjour à tous, merci de votre patience. La réunion va commencer dans un instant."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/zonos-2", sandbase.Params{
	"clean_speaker_background": true,
	"language": "fr_fr",
	"reference_audio": "https://static.sandbase.ai/examples/8d42f524-895d-4bf1-828b-65dbe5e9cee9/input/1fece1c7-113c-4c57-a298-b44ae228507f.mp3",
	"text": "Bonjour à tous, merci de votre patience. La réunion va commencer dans un instant.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible results. Omit for a random seed. range 0– |
| `text` | string | yes | Text to speak in the cloned voice.  |
| `language` | string |  | Text-normalization language code: en_us, en_gb, fr_fr, de, es, it, pt_br, ja, cmn, ko. Other codes skip normalization. default `"en_us"` |
| `accurate_mode` | boolean |  | True gives a closer voice match; false is more expressive. default `true` |
| `reference_audio` | string | yes | Reference voice to clone, as an audio file or URL. A short, clean sample works best.  |
| `clean_speaker_background` | boolean |  | Mark the reference audio as having a clean background. default `false` |

## Details

Zyphra Zonos 2 clones a voice from a short reference clip and speaks your text in it, returning 44.1 kHz mono WAV.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `reference_audio` | audio file or URL, required | — | Voice to clone; a short, clean sample works best. |
| `text` | string, required | — | Text to speak. |
| `language` | string | `en_us` | Normalization code: `en_us`, `en_gb`, `fr_fr`, `de`, `es`, `it`, `pt_br`, `ja`, `cmn`, `ko`. |
| `accurate_mode` | boolean | true | true = closer voice match, false = more expressive. |
| `clean_speaker_background` | boolean | false | Set true when the reference clip has no background noise. |
| `seed` | integer ≥ 0 | — | Fix it to reproduce a result. |

### Billing

$0.01 per started minute of generated audio. The charge uses the measured output length; the estimate before the run assumes 1 minute.

| Output length | Price |
|---|---|
| 30 s | $0.01 |
| 1 min | $0.01 |
| 5 min | $0.05 |

Failed runs are not charged.

### Prompting

- Use 10–30 s of clean single-speaker audio as the reference.

---
Machine-readable: [`catalog/models/sandbase-ai/zonos-2.json`](../../../catalog/models/sandbase-ai/zonos-2.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/zonos-2
