# Chatterbox Speech to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox/speech-to-speech` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.02 per call · **Modes:** async

Chatterbox Speech to Speech by Resemble AI converts a speech recording into another voice while keeping the words and timing, using a target voice sample.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? 600.0) / 60.0)) * 0.02`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox/speech-to-speech", "audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav", "reference_audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox/speech-to-speech', {'audio': 'https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav', 'reference_audio': 'https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resemble-ai/chatterbox/speech-to-speech", {
  "audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav",
  "reference_audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resemble-ai/chatterbox/speech-to-speech", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav",
	"reference_audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Source speech to convert, as an audio file or URL.  |
| `reference_audio` | string | yes | Target voice sample as an audio file or URL (required). The output takes this voice.  |

## Details

Resemble AI Chatterbox Speech to Speech re-voices a speech recording with the voice of a target sample, keeping the words and timing.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Speech to re-voice. |
| `reference_audio` | audio file or URL, required | — | Target voice sample; the output takes this voice. |

### Billing

$0.02 per started minute of source audio, with a one-minute minimum. The charge uses the measured length of `audio`.

| Source audio | Price |
|---|---|
| 30 s | $0.02 |
| 1 min | $0.02 |
| 2 min 10 s | $0.06 |

Failed runs are not charged.

### Also on SandBase

Related: `resemble-ai/chatterbox-hd/speech-to-speech`, `resemble-ai/chatterbox/text-to-speech`.

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox/speech-to-speech.json`](../../../../catalog/models/resemble-ai/chatterbox/speech-to-speech.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox/speech-to-speech
