# MAI Voice 2.1 Flash API: pricing, parameters and code examples

`microsoft/mai-voice-2.1/flash/text-to-speech` · audio model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.015 per run, depending on parameters · **Modes:** async

MAI Voice 2.1 Flash by Microsoft is a low-latency text-to-speech model for voice agents and real-time apps, with 97 prebuilt voices and 33 speaking styles across 28 locales.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.015 |

Formula: `Math.max(1.0, Math.ceil(len(params.text ?? "") / 1000.0)) * 0.015`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-voice-2.1/flash/text-to-speech", "text": "Hello! This is MAI Voice Flash from Microsoft. It responds fast enough for real-time voice agents.", "voice": "en-US-Harper"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/mai-voice-2.1/flash/text-to-speech', {'text': 'Hello! This is MAI Voice Flash from Microsoft. It responds fast enough for real-time voice agents.', 'voice': 'en-US-Harper'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("microsoft/mai-voice-2.1/flash/text-to-speech", {
  "text": "Hello! This is MAI Voice Flash from Microsoft. It responds fast enough for real-time voice agents.",
  "voice": "en-US-Harper"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "microsoft/mai-voice-2.1/flash/text-to-speech", sandbase.Params{
	"text": "Hello! This is MAI Voice Flash from Microsoft. It responds fast enough for real-time voice agents.",
	"voice": "en-US-Harper",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to convert to speech.  |
| `style` | string |  | Speaking style or emotion. Each voice supports its own subset of styles; leave empty for the voice's default delivery. one of: `adventurous`, `agent`, `angry`, `audiobook`, `caringempathy`, `confused`, `curious`, `customer_call_center`, `determined`, `disgusted`, `educational`, `embarrassed` … |
| `voice` | string |  | Prebuilt voice. The locale prefix sets the spoken language, for example `es-MX-Valeria` for Mexican Spanish. one of: `cs-CZ-Grant`, `cs-CZ-Harper`, `da-DK-Grant`, `da-DK-Harper`, `de-DE-Grant`, `de-DE-Harper`, `de-DE-Klaus`, `de-DE-Mia`, `en-AU-Isla`, `en-GB-Emily`, `en-GB-Harry`, `en-IN-Dhruv` …; default `"en-US-Harper"` |
| `output_format` | string |  | Audio format of the generated speech (24 kHz mono). one of: `mp3`, `wav`, `ogg_opus`; default `"mp3"` |

## Details

Microsoft's low-latency text-to-speech model for voice agents. Supports 97 prebuilt voices and 33 speaking styles across 28 locales. Output is 24 kHz mono audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string | — | Text to speak, 1–5,000 characters. |
| `voice` | string | `en-US-Harper` | Prebuilt voice. The locale prefix sets the spoken language, e.g. `zh-CN-Mei`, `es-MX-Valeria`. |
| `style` | string | — | Speaking style or emotion, e.g. `joyful`, `narrator`, `whispering`. Each voice supports its own subset; leave empty for the voice's default delivery. |
| `output_format` | `mp3` / `wav` / `ogg_opus` | `mp3` | Audio format. |

### Billing

$0.015 per started 1,000 characters, with a one-unit minimum.

| Text | Price |
|---|---|
| 200 characters | $0.015 |
| 1,000 characters | $0.015 |
| 2,500 characters | $0.045 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/microsoft/mai-voice-2.1/flash/text-to-speech.json`](../../../../../catalog/models/microsoft/mai-voice-2.1/flash/text-to-speech.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-voice-2.1/flash/text-to-speech
