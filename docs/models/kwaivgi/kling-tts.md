# Kling TTS API: pricing, parameters and code examples

`kwaivgi/kling-tts` · audio model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.007 per call · **Modes:** async

Kling TTS by Kuaishou converts up to 500 characters of text into speech with 46 preset Chinese and English voices and adjustable speaking speed; the same voice IDs are used by Kling lip-sync.

## Pricing

- **$0.007 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-tts", "text": "Once upon a time, a little striped sock woke up in the laundry basket and found its partner was gone. It searched under the bed, behind the dryer, and inside a boot, until at last it heard a tiny voice from the pillowcase.", "voice_id": "calm_story1", "voice_speed": 0.9}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-tts', {'text': 'Once upon a time, a little striped sock woke up in the laundry basket and found its partner was gone. It searched under the bed, behind the dryer, and inside a boot, until at last it heard a tiny voice from the pillowcase.', 'voice_id': 'calm_story1', 'voice_speed': 0.9})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kwaivgi/kling-tts", {
  "text": "Once upon a time, a little striped sock woke up in the laundry basket and found its partner was gone. It searched under the bed, behind the dryer, and inside a boot, until at last it heard a tiny voice from the pillowcase.",
  "voice_id": "calm_story1",
  "voice_speed": 0.9
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kwaivgi/kling-tts", sandbase.Params{
	"text": "Once upon a time, a little striped sock woke up in the laundry basket and found its partner was gone. It searched under the bed, behind the dryer, and inside a boot, until at last it heard a tiny voice from the pillowcase.",
	"voice_id": "calm_story1",
	"voice_speed": 0.9,
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to be converted to speech, up to 500 characters.  |
| `voice_id` | string |  | Preset Kling voice used for synthesis (Chinese and English voices). one of: `genshin_vindi2`, `zhinen_xuesheng`, `AOT`, `ai_shatang`, `genshin_klee2`, `genshin_kirara`, `ai_kaiya`, `oversea_male1`, `ai_chenjiahao_712`, `girlfriend_4_speech02`, `chat1_female_new-3`, `chat_0407_5-1` …; default `"genshin_vindi2"` |
| `voice_speed` | number |  | Rate of speech, 0.8-2.0. default `1`; range 0.8–2 |

## Details

Kling TTS reads up to 500 characters of text with one of 46 preset Chinese and English voices, at 0.8–2× speed. The voice IDs match the ones used by Kling lip-sync.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak, up to 500 characters. |
| `voice_id` | string | `genshin_vindi2` | Preset voice. See the schema for supported values. |
| `voice_speed` | number 0.8–2 | 1 | Speaking rate. |

### Billing

$0.007 per request.

| Request | Price |
|---|---|
| One clip (up to 500 characters) | $0.007 |
| 10 clips | $0.07 |

Failed runs are not charged.

### Also on SandBase

Related: `kwaivgi/kling-video/create-voice`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-tts.json`](../../../catalog/models/kwaivgi/kling-tts.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-tts
