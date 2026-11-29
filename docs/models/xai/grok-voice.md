# Grok Voice API: pricing, parameters and code examples

`xai/grok-voice` · audio model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.0249 per call · **Modes:** async

Grok Voice listens to a recording of a user's speech and replies as a Grok voice agent with spoken audio and its transcript. Optional instructions set the agent's persona, and 28 built-in xAI voices are available.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 30.0) * 0.00083`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xai/grok-voice", "audio": "https://static.sandbase.ai/examples/88c8600b-b2a3-4491-9626-2a449e50bb76/input/12d7134a-3168-4d48-b505-b78cf7b4a8c5.wav", "prompt": "You are a friendly assistant. Answer briefly and concretely."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xai/grok-voice', {'audio': 'https://static.sandbase.ai/examples/88c8600b-b2a3-4491-9626-2a449e50bb76/input/12d7134a-3168-4d48-b505-b78cf7b4a8c5.wav', 'prompt': 'You are a friendly assistant. Answer briefly and concretely.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xai/grok-voice", {
  "audio": "https://static.sandbase.ai/examples/88c8600b-b2a3-4491-9626-2a449e50bb76/input/12d7134a-3168-4d48-b505-b78cf7b4a8c5.wav",
  "prompt": "You are a friendly assistant. Answer briefly and concretely."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xai/grok-voice", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/88c8600b-b2a3-4491-9626-2a449e50bb76/input/12d7134a-3168-4d48-b505-b78cf7b4a8c5.wav",
	"prompt": "You are a friendly assistant. Answer briefly and concretely.",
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

$0.00083 per second of the spoken reply (about $0.05 per minute), using the measured reply length. The quote before submission assumes a 30-second reply.

| Reply | Price |
|---|---|
| 10 s | $0.0083 |
| 30 s | $0.0249 |
| 60 s | $0.0498 |

Failed runs are not charged.

### Prompting

- Keep the persona short and say how long answers should be.

### Also on SandBase

Related: `xai/grok-tts`.

---
Machine-readable: [`catalog/models/xai/grok-voice.json`](../../../catalog/models/xai/grok-voice.json) · Store page: https://www.sandbase.ai/model/xai/grok-voice
