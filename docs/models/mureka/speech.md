# Mureka Speech API: pricing, parameters and code examples

`mureka/speech` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04085 per call · **Modes:** async

Mureka Speech converts up to 500 characters of text into spoken audio with a built-in voice preset or a custom uploaded voice.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 30.0) / 60.0 * 0.0817`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/speech", "text": "Welcome to the studio. Today we will turn a simple idea into a finished song.", "voice": "Ethan"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/speech', {'text': 'Welcome to the studio. Today we will turn a simple idea into a finished song.', 'voice': 'Ethan'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/speech", {
  "text": "Welcome to the studio. Today we will turn a simple idea into a finished song.",
  "voice": "Ethan"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/speech", sandbase.Params{
	"text": "Welcome to the studio. Today we will turn a simple idea into a finished song.",
	"voice": "Ethan",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | Text to synthesize, up to 500 characters.  |
| `voice` | string |  | Built-in voice preset. One of `voice` or `voice_id` is required; do not send both. one of: `Ethan`, `Victoria`, `Jake`, `Luna`, `Emma` |
| `voice_id` | string |  | Custom voice ID returned by `mureka/files/upload` with purpose `voice`. One of `voice` or `voice_id` is required; do not send both.  |

## Details

Mureka Speech reads up to 500 characters of text aloud with one of five built-in voices or a custom voice uploaded through `mureka/files/upload`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required, up to 500 chars | — | Text to speak. |
| `voice` | `Ethan` / `Victoria` / `Jake` / `Luna` / `Emma` | — | Built-in voice. Send `voice` or `voice_id` (one is required). |
| `voice_id` | string | — | From `mureka/files/upload` (purpose `voice`). Not with `voice`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.0817 per minute of generated audio, prorated by the second. The quote before submission assumes 30 seconds; the final charge uses the measured output length.

| Audio length | Price |
|---|---|
| 30 s | $0.04085 |
| 1 min | $0.0817 |

Failed runs are not charged.

### Prompting

- Pick `voice` for a preset or `voice_id` for your own voice; set only one.

### Also on SandBase

Related: `mureka/podcast`, `mureka/files/upload`.

---
Machine-readable: [`catalog/models/mureka/speech.json`](../../../catalog/models/mureka/speech.json) · Store page: https://www.sandbase.ai/model/mureka/speech
