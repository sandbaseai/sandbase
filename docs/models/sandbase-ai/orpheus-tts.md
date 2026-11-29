# Orpheus TTS API: pricing, parameters and code examples

`sandbase-ai/orpheus-tts` · audio model · sandbase-ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0034 per run, depending on parameters · **Modes:** async

Orpheus TTS is a Llama-based English speech model that reads text with human-like intonation in eight voices and renders inline emotive tags such as <laugh>, <sigh>, and <gasp>.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.0034 |

Formula: `len(params.text ?? "") / 1000 * 0.05`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/orpheus-tts", "text": "I just found a hidden treasure in the backyard! <gasp> Check it out!", "voice": "tara"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/orpheus-tts', {'text': 'I just found a hidden treasure in the backyard! <gasp> Check it out!', 'voice': 'tara'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/orpheus-tts", {
  "text": "I just found a hidden treasure in the backyard! <gasp> Check it out!",
  "voice": "tara"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/orpheus-tts", sandbase.Params{
	"text": "I just found a hidden treasure in the backyard! <gasp> Check it out!",
	"voice": "tara",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to speak. Emotive tags are supported: <laugh>, <chuckle>, <sigh>, <cough>, <sniffle>, <groan>, <yawn>, <gasp>.  |
| `voice` | string |  | Voice preset. one of: `tara`, `leah`, `jess`, `leo`, `dan`, `mia`, `zac`, `zoe`; default `"tara"` |

## Details

Orpheus TTS is a Llama-based English speech model with eight voices and natural, expressive delivery, including inline emotive tags such as `<laugh>` and `<sigh>`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak; supports `<laugh>`, `<chuckle>`, `<sigh>`, `<cough>`, `<sniffle>`, `<groan>`, `<yawn>`, `<gasp>`. |
| `voice` | `tara` / `leah` / `jess` / `leo` / `dan` / `mia` / `zac` / `zoe` | `tara` | Voice preset. |

### Billing

$0.05 per 1,000 characters, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.01 |
| 1,000 characters | $0.05 |
| 5,000 characters | $0.25 |

Failed runs are not charged.

### Prompting

- Place emotive tags where the sound should occur, e.g. `That's hilarious <laugh> anyway...`.

---
Machine-readable: [`catalog/models/sandbase-ai/orpheus-tts.json`](../../../catalog/models/sandbase-ai/orpheus-tts.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/orpheus-tts
