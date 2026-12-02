# VibeVoice 1.5B API: pricing, parameters and code examples

`microsoft/vibevoice` · audio model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** async

VibeVoice 1.5B by Microsoft generates long-form, expressive speech with up to four speakers in one conversation, using preset voices or voice samples. It suits podcasts and multi-character dialogue.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `Math.max(1.0, Math.round((usage.duration ?? 60.0) / 15.0)) * 0.01`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/vibevoice", "speakers": [{"preset": "Alice [EN]"}, {"preset": "Carter [EN]"}, {"preset": "Maya [EN]"}], "text": "Speaker 0: Okay, the plan is four nights in Algonquin, starting at Canoe Lake.\nSpeaker 1: Four nights means at least three portages. Who'\''s carrying the canoe?\nSpeaker 2: Not me, I'\''m carrying the food barrel. That'\''s heavier anyway.\nSpeaker 0: Fair. And we hang it high every night, the bears up there are smart.\nSpeaker 1: Then I want the campsite with the rock ledge. Sunset swims every evening."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/vibevoice', {'speakers': [{'preset': 'Alice [EN]'}, {'preset': 'Carter [EN]'}, {'preset': 'Maya [EN]'}], 'text': "Speaker 0: Okay, the plan is four nights in Algonquin, starting at Canoe Lake.\nSpeaker 1: Four nights means at least three portages. Who's carrying the canoe?\nSpeaker 2: Not me, I'm carrying the food barrel. That's heavier anyway.\nSpeaker 0: Fair. And we hang it high every night, the bears up there are smart.\nSpeaker 1: Then I want the campsite with the rock ledge. Sunset swims every evening."})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("microsoft/vibevoice", {
  "speakers": [
    {
      "preset": "Alice [EN]"
    },
    {
      "preset": "Carter [EN]"
    },
    {
      "preset": "Maya [EN]"
    }
  ],
  "text": "Speaker 0: Okay, the plan is four nights in Algonquin, starting at Canoe Lake.\nSpeaker 1: Four nights means at least three portages. Who's carrying the canoe?\nSpeaker 2: Not me, I'm carrying the food barrel. That's heavier anyway.\nSpeaker 0: Fair. And we hang it high every night, the bears up there are smart.\nSpeaker 1: Then I want the campsite with the rock ledge. Sunset swims every evening."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "microsoft/vibevoice", sandbase.Params{
	"speakers": []any{map[string]any{
		"preset": "Alice [EN]",
	}, map[string]any{
		"preset": "Carter [EN]",
	}, map[string]any{
		"preset": "Maya [EN]",
	}},
	"text": "Speaker 0: Okay, the plan is four nights in Algonquin, starting at Canoe Lake.\nSpeaker 1: Four nights means at least three portages. Who's carrying the canoe?\nSpeaker 2: Not me, I'm carrying the food barrel. That's heavier anyway.\nSpeaker 0: Fair. And we hang it high every night, the bears up there are smart.\nSpeaker 1: Then I want the campsite with the rock ledge. Sunset swims every evening.",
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
| `text` | string | yes | The script to speak. For dialogue, start each line with `Speaker 0:`, `Speaker 1:` and so on; the number is the index into `speakers`.  |
| `speakers` | array | yes | Voices for the speakers in order: item 0 is `Speaker 0`, item 1 is `Speaker 1`, up to 4. Each item uses a `preset` voice, or an `audio_url` voice sample (audio file or URL) that overrides the preset.  |

## Details

Microsoft VibeVoice 1.5B turns a script of up to 90,000 characters into long-form speech with up to four speakers, each a preset voice or a cloned voice sample.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Script; prefix lines with `Speaker 0:`…`Speaker 3:` for dialogue. |
| `speakers` | array of objects (1–4), required | — | 1–4 items `{preset}` or `{audio_url}` in speaker order; presets: `Alice [EN]`, `Carter [EN]`, `Frank [EN]`, `Mary [EN] (Background Music)`, `Maya [EN]`, `Anchen [ZH] (Background Music)`, `Bowen [ZH]`, `Xinran [ZH]`. |
| `seed` | integer | — | Fix it to reproduce a result. |

### Billing

$0.04 per minute of generated speech, rounded to the nearest 15 seconds (minimum 15 seconds). The charge uses the measured output length; the estimate before the run assumes 1 minute.

| Output length | Price |
|---|---|
| 30 s | $0.02 |
| 1 min | $0.04 |
| 5 min | $0.20 |

Failed runs are not charged.

### Prompting

- Keep one speaker per line and match `Speaker N` to the order of `speakers`.
- Presets marked (Background Music) add music under the voice.

### Also on SandBase

Related: `microsoft/vibevoice/7b`, `microsoft/vibevoice/0.5b`.

---
Machine-readable: [`catalog/models/microsoft/vibevoice.json`](../../../catalog/models/microsoft/vibevoice.json) · Store page: https://www.sandbase.ai/model/microsoft/vibevoice
