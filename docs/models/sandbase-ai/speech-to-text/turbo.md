# Canary Speech to Text Turbo API: pricing, parameters and code examples

`sandbase-ai/speech-to-text/turbo` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.048 per call · **Modes:** async

A faster variant of the NVIDIA Canary speech-to-text model for long recordings. It returns the transcript with built-in punctuation and capitalization.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) * 0.0008`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/speech-to-text/turbo", "audio": "https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/speech-to-text/turbo', {'audio': 'https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/speech-to-text/turbo", {
  "audio": "https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/speech-to-text/turbo", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Audio file or URL to transcribe. Long recordings are supported.  |
| `punctuation` | boolean |  | Whether to use Canary's built-in punctuation and capitalization. default `true` |

## Details

Faster NVIDIA Canary transcription for long recordings, with built-in punctuation and capitalization.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to transcribe. |
| `punctuation` | boolean | true | Add punctuation and capitalization. |

### Output

| Field | Notes |
|---|---|
| `text` | Full transcript. |

### Billing

$0.0008 per second of input audio ($0.048 per minute), billed per started second of the measured length. If the length cannot be read, the quote assumes 10 minutes.

| Audio | Price |
|---|---|
| 1 min | $0.048 |
| 10 min | $0.48 |
| 30 min | $1.44 |

Failed runs are not charged.

### Also on SandBase

Related: `sandbase-ai/speech-to-text`, `openai/wizper`.

---
Machine-readable: [`catalog/models/sandbase-ai/speech-to-text/turbo.json`](../../../../catalog/models/sandbase-ai/speech-to-text/turbo.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/speech-to-text/turbo
