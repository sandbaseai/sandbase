# ElevenLabs Audio Isolation API: pricing, parameters and code examples

`elevenlabs/audio-isolation` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.11 per call · **Modes:** async

ElevenLabs Audio Isolation removes background noise and music from an audio or video file and returns the clean speech track.

## Pricing

- Depends on parameters (`params.audio`, `params.video`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? media_duration(params.video) ?? 3600.0) / 60.0)) * 0.11`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/audio-isolation", "audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/audio-isolation', {'audio': 'https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("elevenlabs/audio-isolation", {
  "audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "elevenlabs/audio-isolation", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string |  | Audio file or URL to clean. Provide either `audio` or `video`.  |
| `video` | string |  | Video file or URL to extract clean speech from. Provide either `audio` or `video`.  |

## Details

ElevenLabs Audio Isolation strips background noise, music, and room sound from a recording and keeps the voice. It accepts an audio file or a video file.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL | — | Recording to clean. |
| `video` | video file or URL | — | Use instead of `audio` to clean the speech in a video. |

Provide one of `audio` or `video`. The output is an audio file.

### Billing

$0.11 per started minute of input. The charge uses the measured media length.

| Input | Price |
|---|---|
| Up to 1 min | $0.11 |
| 5 min | $0.55 |
| 30 min | $3.30 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/audio-isolation.json`](../../../catalog/models/elevenlabs/audio-isolation.json) · Store page: https://www.sandbase.ai/model/elevenlabs/audio-isolation
