# ElevenLabs Forced Alignment API: pricing, parameters and code examples

`elevenlabs/forced-alignment` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.22 per call · **Modes:** async

ElevenLabs Forced Alignment matches a known transcript to an audio file and returns start and end timestamps for every word and character.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? 36000.0) / 3600.0)) * 0.22`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/forced-alignment", "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3", "text": "<text>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/forced-alignment', {'audio': 'https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3', 'text': '<text>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("elevenlabs/forced-alignment", {
  "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3",
  "text": "<text>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "elevenlabs/forced-alignment", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3",
	"text": "<text>",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | Transcript of the audio to align.  |
| `audio` | string | yes | Audio file or URL to align. Up to 3 GB and 10 hours of audio.  |

## Details

ElevenLabs Forced Alignment takes an audio file and its transcript and returns when each word and character is spoken. Use it for subtitles, karaoke-style highlighting, and lip-sync timing when you already have the text.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Up to 3 GB and 10 hours. |
| `text` | string, required | — | Transcript to align with the audio. |

### Output

`words` (text, start, end, loss per word), `characters` (text, start, end per character) and the average `loss`.

### Billing

$0.22 per started hour of input audio, minimum 1 hour. The charge uses the measured audio length.

| Audio | Price |
|---|---|
| Up to 1 h | $0.22 |
| 2 h | $0.44 |
| 10 h | $2.20 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/forced-alignment.json`](../../../catalog/models/elevenlabs/forced-alignment.json) · Store page: https://www.sandbase.ai/model/elevenlabs/forced-alignment
