# MAI Transcribe 2.5 API: pricing, parameters and code examples

`microsoft/mai-transcribe-2.5` · audio model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001667 per call · **Modes:** sync

MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes audio in 65 languages with automatic language detection, mixed-language speech, and optional speaker labels.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `Math.max(1.0, Math.ceil((usage.duration ?? media_duration(params.audio) ?? 18000.0) / 60.0)) * 0.001667`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-transcribe-2.5", "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/mai-transcribe-2.5', {'audio': 'https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("microsoft/mai-transcribe-2.5", {
  "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "microsoft/mai-transcribe-2.5", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3",
})
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | URL of the audio file to transcribe (WAV, MP3, FLAC, or OGG).  |
| `diarize` | boolean |  | Label which speaker said each part of the transcript. default `false` |
| `language` | string |  | ISO-639-1 language code. Omit to detect the language automatically.  |

## Details

MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes 65 languages, detects the language automatically, handles speech that switches between languages, and can label speakers.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio URL, required | — | WAV, MP3, FLAC, or OGG. Up to 25 MB. |
| `language` | string | — | ISO-639-1 code such as `en` or `zh`. Omit to detect. |
| `diarize` | boolean | false | Label who is speaking. |
### Billing
$0.001667 per started minute of audio ($0.10 per hour), minimum 1 minute. The final charge uses the measured audio length.
| Audio | Price |
|---|---|
| 1 min | $0.001667 |
| 10 min | $0.01667 |
| 60 min | $0.10 |
Failed runs are not charged.
### Also on SandBase
Related: `elevenlabs/scribe-v2`, `microsoft/mai-image-2.7`.

---
Machine-readable: [`catalog/models/microsoft/mai-transcribe-2.5.json`](../../../catalog/models/microsoft/mai-transcribe-2.5.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-transcribe-2.5
