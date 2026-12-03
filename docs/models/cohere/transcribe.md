# Cohere Transcribe API: pricing, parameters and code examples

`cohere/transcribe` · audio model · Cohere · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.004167 per call · **Modes:** async

Cohere Transcribe converts recorded speech in 14 languages into accurate text with optional punctuation and capitalization. It is built for search, analytics and automation over business audio such as calls and meetings.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) * 0.25 / 3600.0`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cohere/transcribe", "audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cohere/transcribe', {'audio': 'https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cohere/transcribe", {
  "audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cohere/transcribe", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Audio file or URL to transcribe. Supported formats: mp3, mp4, mpeg, mpga, m4a, wav, webm, ogg, flac.  |
| `language` | string |  | Language of the audio (ISO 639-1 code). one of: `en`, `fr`, `de`, `it`, `es`, `pt`, `el`, `nl`, `pl`, `zh`, `ja`, `ko` …; default `"en"` |
| `punctuation` | boolean |  | Whether to include punctuation and capitalization in the output. default `true` |

## Details

Cohere Transcribe turns recorded speech in 14 languages into clean text, ready for search, analytics and automation.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to transcribe (mp3, mp4, m4a, wav, webm, ogg, flac). |
| `language` | string | `en` | Spoken language of the recording. |
| `punctuation` | boolean | true | Add punctuation and capitalization. |

### Output

| Field | Notes |
|---|---|
| `text` | Full transcript. |

### Billing

$0.25 per hour of input audio ($0.004167 per minute), billed per started second of the measured audio length. If the length cannot be read, the quote assumes 10 minutes.

| Audio | Price |
|---|---|
| 1 min | $0.004167 |
| 10 min | $0.041667 |
| 60 min | $0.25 |

Failed runs are not charged.

### Also on SandBase

Related: `openai/wizper`, `elevenlabs/scribe-v2`.

---
Machine-readable: [`catalog/models/cohere/transcribe.json`](../../../catalog/models/cohere/transcribe.json) · Store page: https://www.sandbase.ai/model/cohere/transcribe
