# F5 TTS API: pricing, parameters and code examples

`sandbase-ai/f5-tts` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0081 per run, depending on parameters · **Modes:** async

F5 TTS clones a voice from a reference clip and speaks new text in it, using the F5-TTS or E2-TTS flow-matching model, with optional silence removal.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.0081 |

Formula: `len(params.text ?? "") / 1000 * 0.05`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/f5-tts", "reference_audio": "https://static.sandbase.ai/examples/77d7adfd-d725-4fa8-81ee-54cc99d62db9/input/c576ccbe-4642-4e13-81fc-090e562f1610.wav", "reference_text": "Some call me nature, others call me mother nature.", "text": "I don'\''t really care what you call me. I'\''ve been a silent spectator, watching species evolve, empires rise and fall. But always remember, I am mighty and enduring."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/f5-tts', {'reference_audio': 'https://static.sandbase.ai/examples/77d7adfd-d725-4fa8-81ee-54cc99d62db9/input/c576ccbe-4642-4e13-81fc-090e562f1610.wav', 'reference_text': 'Some call me nature, others call me mother nature.', 'text': "I don't really care what you call me. I've been a silent spectator, watching species evolve, empires rise and fall. But always remember, I am mighty and enduring."})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/f5-tts", {
  "reference_audio": "https://static.sandbase.ai/examples/77d7adfd-d725-4fa8-81ee-54cc99d62db9/input/c576ccbe-4642-4e13-81fc-090e562f1610.wav",
  "reference_text": "Some call me nature, others call me mother nature.",
  "text": "I don't really care what you call me. I've been a silent spectator, watching species evolve, empires rise and fall. But always remember, I am mighty and enduring."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/f5-tts", sandbase.Params{
	"reference_audio": "https://static.sandbase.ai/examples/77d7adfd-d725-4fa8-81ee-54cc99d62db9/input/c576ccbe-4642-4e13-81fc-090e562f1610.wav",
	"reference_text": "Some call me nature, others call me mother nature.",
	"text": "I don't really care what you call me. I've been a silent spectator, watching species evolve, empires rise and fall. But always remember, I am mighty and enduring.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to convert to speech (up to 5,000 characters).  |
| `tts_model` | string |  | Model used for synthesis. one of: `F5-TTS`, `E2-TTS`; default `"F5-TTS"` |
| `reference_text` | string |  | Transcript of the reference audio. When empty, speech recognition generates it. default `""` |
| `remove_silence` | boolean |  | Remove silence from the output audio. default `true` |
| `reference_audio` | string | yes | Reference voice to clone, as an audio file or URL.  |

## Details

F5 TTS speaks up to 5,000 characters of text in a voice cloned from a reference clip, using the F5-TTS or E2-TTS model.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `reference_audio` | audio file or URL, required | — | Voice to clone. |
| `reference_text` | string | `` | Transcript of the reference clip; auto-transcribed when empty. |
| `tts_model` | `F5-TTS` / `E2-TTS` | `F5-TTS` | Synthesis model. |
| `remove_silence` | boolean | true | Trim silences from the output. |

### Billing

$0.05 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.01 |
| 1,000 characters | $0.05 |
| 5,000 characters | $0.25 |

Failed runs are not charged.

### Prompting

- Provide `reference_text` for the clip to avoid transcription errors.

---
Machine-readable: [`catalog/models/sandbase-ai/f5-tts.json`](../../../catalog/models/sandbase-ai/f5-tts.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/f5-tts
