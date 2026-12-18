# MAI Transcribe 2.5 API: pricing, parameters and code examples

`microsoft/mai-transcribe-2.5` · audio model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001667 per call · **Modes:** sync

MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes audio in 65 languages with automatic language detection, mixed-language speech, and optional speaker labels.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `Math.ceil(usage.duration ?? ((output.duration_ms ?? -1.0) >= 0.0 ? output.duration_ms / 1000.0 : (media_duration(params.audio) ?? 60.0))) * 0.10 / 3600.0`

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
| `audio` | string | yes | URL of the audio file to transcribe (WAV, MP3, FLAC, or Ogg-Opus; up to 2 hours and 250 MB).  |
| `diarize` | boolean |  | Label which speaker said each part of the transcript. default `false` |
| `keywords` | array |  | Words or phrases to bias recognition toward, such as product names, people, or domain terms. Up to 10,000.  |
| `language` | string |  | ISO-639-1 language code. Omit to detect the language automatically.  |
| `timestamps` | string |  | Timing detail in the result: none, per segment, or per word (adds start and duration to every word). one of: `none`, `segment`, `word`; default `"none"` |
| `transcribe_style` | string |  | verbatim keeps filler words and false starts; clean removes them for readable text. one of: `verbatim`, `clean`; default `"verbatim"` |
| `profanity_filter_mode` | string |  | How profanity appears in the transcript: None keeps the words, Masked replaces them with asterisks, Removed drops them, Tags wraps them in profanity tags. Omit to use the model default (Masked). one of: `None`, `Masked`, `Removed`, `Tags` |

## Details

MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes 65 languages, detects the language automatically, handles speech that switches between languages, and can label speakers and time every word.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio URL, required | — | WAV, MP3, FLAC, or Ogg-Opus. Up to 2 hours and 250 MB. |
| `language` | string | — | ISO-639-1 code such as `en` or `zh`. Omit to detect. |
| `diarize` | boolean | false | Label who is speaking. |
| `timestamps` | `none`, `segment`, `word` | `none` | `word` adds start and duration to every word. |
| `transcribe_style` | `verbatim`, `clean` | `verbatim` | `clean` removes filler words and false starts. |
| `keywords` | array of strings | — | Terms to bias recognition toward, up to 10,000. |
| `profanity_filter_mode` | `None`, `Masked`, `Removed`, `Tags` | `Masked` | `None` keeps profanity as spoken. |

### Output

Each result has `text` (the full transcript), `duration_ms`, and `phrases`. A phrase has `text`, `offsetMilliseconds`, `durationMilliseconds`, `locale`, and `confidence`; `speaker` when `diarize` is on; and `words` when `timestamps` is `word`.

### OpenAI-compatible endpoint

`POST /v1/audio/transcriptions` accepts the OpenAI form: `file` (upload) or `file_url`, `model`, `language`, `response_format` (`json`, `text`, `verbose_json`, `diarized_json`), and `timestamp_granularities[]` (`word`, `segment`). Extra fields: `diarize`, `transcribe_style`, `keywords[]`, `profanity_filter_mode`. Azure options can also be nested as `provider={"options":{"azure":{"diarization":{"enabled":true},"profanityFilterMode":"None"}}}` or `provider_options={"azure":{...}}`; only `diarization.enabled` and `profanityFilterMode` are accepted there, and a value that conflicts with the top-level field returns 400.

```bash
curl https://api.sandbase.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -F model=microsoft/mai-transcribe-2.5 \
  -F file=@call.mp3 \
  -F response_format=verbose_json \
  -F "timestamp_granularities[]=word" \
  -F "timestamp_granularities[]=segment" \
  -F diarize=true
```

`verbose_json` returns `language`, `duration` (seconds), `segments` (`id`, `start`, `end`, `text`, plus `speaker` when diarized), and `words` (`word`, `start`, `end`). `diarized_json` labels speakers `A`, `B`, and so on. `srt`, `vtt`, and streaming are not supported.

Limits on this endpoint:

- `file` uploads are up to 100 MB. Send larger audio (up to 250 MB and 2 hours) with `file_url`.
- Uploaded audio is streamed to the model and not stored, so the run cannot be replayed later.
- `prompt` and `temperature` are accepted and ignored: MAI Transcribe has no prompt or temperature setting. Use `keywords[]` to steer recognition of names and terms.
- Only `microsoft/mai-transcribe-2.5` is available here.

On `/v1/run`, `audio` also accepts an inline `data:audio/...;base64,` URI up to 100 MB.

### Billing

$0.10 per hour of audio, billed per second (rounded up to the next second). The charge uses the audio length reported by the model.

| Audio | Price |
|---|---|
| 30 s | $0.000833 |
| 1 min | $0.001667 |
| 10 min | $0.01667 |
| 60 min | $0.10 |

Diarization, word timestamps, and keywords do not change the price. Failed runs are not charged.

### Also on SandBase

Related: `elevenlabs/scribe-v2`, `microsoft/mai-image-2.7`.

---
Machine-readable: [`catalog/models/microsoft/mai-transcribe-2.5.json`](../../../catalog/models/microsoft/mai-transcribe-2.5.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-transcribe-2.5
