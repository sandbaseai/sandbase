# Chatterbox Text to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox/text-to-speech` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.001525 per run, depending on parameters · **Modes:** async

Chatterbox by Resemble AI turns English text into expressive speech, with emotive tags such as <laugh> and <sigh>, an exaggeration control, and zero-shot voice cloning from a reference clip.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.001525 |

Formula: `len(params.text ?? "") / 1000 * 0.025`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox/text-to-speech", "reference_audio": "https://static.sandbase.ai/examples/6994eb4f-a67f-41d2-8fac-f5e1133b0eea/input/86d240a5-1a61-4e2c-a3e9-950b902219ff.mp3", "text": "I just found a hidden treasure in the backyard! Check it out!"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox/text-to-speech', {'reference_audio': 'https://static.sandbase.ai/examples/6994eb4f-a67f-41d2-8fac-f5e1133b0eea/input/86d240a5-1a61-4e2c-a3e9-950b902219ff.mp3', 'text': 'I just found a hidden treasure in the backyard! Check it out!'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resemble-ai/chatterbox/text-to-speech", {
  "reference_audio": "https://static.sandbase.ai/examples/6994eb4f-a67f-41d2-8fac-f5e1133b0eea/input/86d240a5-1a61-4e2c-a3e9-950b902219ff.mp3",
  "text": "I just found a hidden treasure in the backyard! Check it out!"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resemble-ai/chatterbox/text-to-speech", sandbase.Params{
	"reference_audio": "https://static.sandbase.ai/examples/6994eb4f-a67f-41d2-8fac-f5e1133b0eea/input/86d240a5-1a61-4e2c-a3e9-950b902219ff.mp3",
	"text": "I just found a hidden treasure in the backyard! Check it out!",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible results. Omit for a random seed.  |
| `text` | string | yes | The text to convert to speech (up to 5,000 characters). Supports emotive tags: <laugh>, <chuckle>, <sigh>, <cough>, <sniffle>, <groan>, <yawn>, <gasp>.  |
| `exaggeration` | number |  | Exaggeration of the delivery (0 = none, 1 = maximum). default `0.25`; range 0–1 |
| `reference_audio` | string |  | Optional reference voice as an audio file or URL. The model matches its voice, style, and tone. When omitted, a default demo voice is used.  |

## Details

Resemble AI Chatterbox speaks up to 5,000 characters of English text with emotive tags, an exaggeration control, and zero-shot voice matching from a reference clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak; supports tags such as `<laugh>` and `<sigh>`. |
| `reference_audio` | audio file or URL | — | Voice to match; a default voice is used when omitted. |
| `exaggeration` | number 0–1 | 0.25 | 0 = neutral, 1 = most exaggerated. |
| `seed` | integer | — | Fix it to reproduce a result. |

### Billing

$0.025 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.005 |
| 1,000 characters | $0.025 |
| 5,000 characters | $0.125 |

Failed runs are not charged.

### Prompting

- Add emotive tags inline, e.g. `That's hilarious <laugh>`.

### Also on SandBase

Related: `resemble-ai/chatterbox/text-to-speech/multilingual`, `resemble-ai/chatterbox-hd/text-to-speech`, `resemble-ai/chatterbox/speech-to-speech`.

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox/text-to-speech.json`](../../../../catalog/models/resemble-ai/chatterbox/text-to-speech.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox/text-to-speech
