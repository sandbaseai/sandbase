# Chatterbox HD Speech to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox-hd/speech-to-speech` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.02 per call · **Modes:** async

Chatterbox HD Speech to Speech by Resemble AI converts a speech recording into one of nine preset voices or a voice from a sample, with optional 48 kHz output.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? 600.0) / 60.0)) * 0.02`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox-hd/speech-to-speech", "audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav", "reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox-hd/speech-to-speech', {'audio': 'https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav', 'reference_audio': 'https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resemble-ai/chatterbox-hd/speech-to-speech", {
  "audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav",
  "reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resemble-ai/chatterbox-hd/speech-to-speech", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav",
	"reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav",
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
| `voice` | string |  | Preset target voice. Ignored when `reference_audio` is set; a random voice is used when neither is given. one of: `Aurora`, `Blade`, `Britney`, `Carl`, `Cliff`, `Richard`, `Rico`, `Siobhan`, `Vicky` |
| `high_quality` | boolean |  | Upscale the output audio to 48 kHz (slower). Otherwise the output is 24 kHz. default `false` |
| `reference_audio` | string |  | Target voice sample as an audio file or URL. Overrides `voice`.  |

## Details

Resemble AI Chatterbox HD Speech to Speech re-voices a speech recording with a preset voice or a target voice sample, with optional 48 kHz output.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Speech to re-voice. |
| `voice` | `Aurora` / `Blade` / `Britney` / `Carl` / `Cliff` / `Richard` / `Rico` / `Siobhan` / `Vicky` | — | Preset target voice; random when neither is set. |
| `reference_audio` | audio file or URL | — | Target voice sample; overrides `voice`. |
| `high_quality` | boolean | false | 48 kHz output instead of 24 kHz; slower. |

### Billing

$0.02 per started minute of source audio, with a one-minute minimum. The charge uses the measured length of `audio`.

| Source audio | Price |
|---|---|
| 30 s | $0.02 |
| 1 min | $0.02 |
| 2 min 10 s | $0.06 |

Failed runs are not charged.

### Also on SandBase

Related: `resemble-ai/chatterbox/speech-to-speech`, `resemble-ai/chatterbox-hd/text-to-speech`.

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox-hd/speech-to-speech.json`](../../../../catalog/models/resemble-ai/chatterbox-hd/speech-to-speech.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox-hd/speech-to-speech
