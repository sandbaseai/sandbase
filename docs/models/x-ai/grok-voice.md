# Grok Voice API: pricing, parameters and code examples

`x-ai/grok-voice` · audio model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** async

Grok Voice listens to a recording of a user's speech and replies as a Grok voice agent with spoken audio and its transcript. Optional instructions set the agent's persona, and 28 built-in xAI voices are available.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 30.0) * 0.0013333`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-voice", "audio": "https://static.sandbase.ai/examples/1a8484f1-bb0b-4717-8af1-7c0a74a32c1c/input/0f0105d0-a655-47c7-9d95-09fde6ac6f57.wav", "prompt": "You are a friendly travel guide. Answer in two short sentences.", "voice": "eve"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-voice', {'audio': 'https://static.sandbase.ai/examples/1a8484f1-bb0b-4717-8af1-7c0a74a32c1c/input/0f0105d0-a655-47c7-9d95-09fde6ac6f57.wav', 'prompt': 'You are a friendly travel guide. Answer in two short sentences.', 'voice': 'eve'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("x-ai/grok-voice", {
  "audio": "https://static.sandbase.ai/examples/1a8484f1-bb0b-4717-8af1-7c0a74a32c1c/input/0f0105d0-a655-47c7-9d95-09fde6ac6f57.wav",
  "prompt": "You are a friendly travel guide. Answer in two short sentences.",
  "voice": "eve"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "x-ai/grok-voice", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/1a8484f1-bb0b-4717-8af1-7c0a74a32c1c/input/0f0105d0-a655-47c7-9d95-09fde6ac6f57.wav",
	"prompt": "You are a friendly travel guide. Answer in two short sentences.",
	"voice": "eve",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Audio file or URL with the user's speech. Most common formats are supported; maximum duration 10 minutes, maximum file size 50 MB.  |
| `voice` | string |  | Built-in xAI voice for the agent's reply. Uses Grok's default voice when omitted. one of: `carina`, `zagan`, `helix`, `orion`, `luna`, `iris`, `altair`, `zenith`, `perseus`, `helios`, `lux`, `kepler` … |
| `prompt` | string |  | Optional instructions describing the agent's persona and conversation context (up to 20,000 characters). Uses Grok's default persona when omitted.  |

## Details

Grok Voice turns a spoken question (up to 10 minutes) into a spoken Grok reply plus its transcript, with 28 built-in voices.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | User speech, up to 10 minutes and 50 MB. |
| `prompt` | string | — | Persona and context for the agent; omit for Grok's default. |
| `voice` | string | — | Reply voice; omit for Grok's default. See the schema for supported values. |

### Output

| Field | Notes |
|---|---|
| `url` | Spoken reply (WAV, 24 kHz mono). |
| `content_type` | MIME type of the reply. |
| `text` | Transcript of the reply (empty when not provided). |
| `duration` | Reply length in seconds. |

### Billing

$0.08 per minute of the spoken reply (xAI's price), billed per second on the measured reply length. The quote before submission assumes a 30-second reply.

| Reply | Price |
|---|---|
| 10 s | $0.0133 |
| 30 s | $0.04 |
| 60 s | $0.08 |

Failed runs are not charged.

### Prompting

- Keep the persona short and say how long answers should be.

### Also on SandBase

Related: `xai/grok-tts`.

---
Machine-readable: [`catalog/models/x-ai/grok-voice.json`](../../../catalog/models/x-ai/grok-voice.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-voice
