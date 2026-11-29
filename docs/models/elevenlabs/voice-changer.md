# ElevenLabs Voice Changer API: pricing, parameters and code examples

`elevenlabs/voice-changer` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.3 per call · **Modes:** async

ElevenLabs Voice Changer re-voices a recording with a different voice while keeping the original timing, emotion, and delivery.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? 300.0) / 60.0)) * 0.3`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/voice-changer", "audio": "https://static.sandbase.ai/examples/a14c197d-e7d5-4d96-8c74-be8a46b6af2d/input/acfb5f5e-dc78-4737-b0b8-754f06dd0194.mp3", "voice": "Aria"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/voice-changer', {'audio': 'https://static.sandbase.ai/examples/a14c197d-e7d5-4d96-8c74-be8a46b6af2d/input/acfb5f5e-dc78-4737-b0b8-754f06dd0194.mp3', 'voice': 'Aria'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("elevenlabs/voice-changer", {
  "audio": "https://static.sandbase.ai/examples/a14c197d-e7d5-4d96-8c74-be8a46b6af2d/input/acfb5f5e-dc78-4737-b0b8-754f06dd0194.mp3",
  "voice": "Aria"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "elevenlabs/voice-changer", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/a14c197d-e7d5-4d96-8c74-be8a46b6af2d/input/acfb5f5e-dc78-4737-b0b8-754f06dd0194.mp3",
	"voice": "Aria",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Speech audio file or URL to convert.  |
| `voice` | string |  | Target voice name or voice ID. default `"Rachel"` |
| `remove_background_noise` | boolean |  | Remove background noise from the input with ElevenLabs audio isolation before converting. default `false` |

## Details

ElevenLabs Voice Changer (speech-to-speech) turns a spoken recording into a different voice. The timing, emotion, and inflection of the original performance carry over.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Speech to convert. |
| `voice` | string | `Rachel` | Target voice name or ID. |
| `remove_background_noise` | boolean | false | Clean the input before converting. |

### Billing

$0.30 per started minute of input audio. The charge uses the measured audio length.

| Audio | Price |
|---|---|
| Up to 1 min | $0.30 |
| 3 min | $0.90 |
| 5 min | $1.50 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/voice-changer.json`](../../../catalog/models/elevenlabs/voice-changer.json) · Store page: https://www.sandbase.ai/model/elevenlabs/voice-changer
