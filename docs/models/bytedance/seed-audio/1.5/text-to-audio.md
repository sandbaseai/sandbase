# Seed Audio 1.5 Text to Audio API: pricing, parameters and code examples

`bytedance/seed-audio/1.5/text-to-audio` · audio model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.15 per call · **Modes:** async

Seed Audio 1.5 Text to Audio by ByteDance generates speech, music, and sound effects together from a text prompt, with up to six reference audio clips or one reference image. Speed, pitch, volume, and output format are adjustable.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 60.0) / 60.0 * 0.15`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed-audio/1.5/text-to-audio", "prompt": "A rainy night in a quiet jazz bar. Soft rain on the windows, a slow upright bass and brushed drums in the background, glasses clinking. A tired male bartender says in English, low and warm: '\''Last call, folks. The rain isn'\''t stopping tonight.'\'' A woman laughs softly and replies: '\''Then pour me one more.'\''"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seed-audio/1.5/text-to-audio', {'prompt': "A rainy night in a quiet jazz bar. Soft rain on the windows, a slow upright bass and brushed drums in the background, glasses clinking. A tired male bartender says in English, low and warm: 'Last call, folks. The rain isn't stopping tonight.' A woman laughs softly and replies: 'Then pour me one more.'"})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seed-audio/1.5/text-to-audio", {
  "prompt": "A rainy night in a quiet jazz bar. Soft rain on the windows, a slow upright bass and brushed drums in the background, glasses clinking. A tired male bartender says in English, low and warm: 'Last call, folks. The rain isn't stopping tonight.' A woman laughs softly and replies: 'Then pour me one more.'"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seed-audio/1.5/text-to-audio", sandbase.Params{
	"prompt": "A rainy night in a quiet jazz bar. Soft rain on the windows, a slow upright bass and brushed drums in the background, glasses clinking. A tired male bartender says in English, low and warm: 'Last call, folks. The rain isn't stopping tonight.' A woman laughs softly and replies: 'Then pour me one more.'",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string |  | One reference image file or URL (300-6000 px per side, aspect ratio 0.4-2.5, up to 10 MB). Cannot be combined with reference audio.  |
| `pitch` | integer |  | Pitch shift in semitones. 0 is normal pitch. default `0`; range -12–12 |
| `speed` | number |  | Speech speed. 1.0 is normal speed. default `1`; range 0.5–2 |
| `prompt` | string | yes | Lines to perform plus the speaker, language, emotion, pace, music, and sound effects.  |
| `volume` | number |  | Volume multiplier. 1.0 is normal volume. default `1`; range 0.5–2 |
| `sample_rate` | integer |  | Sample rate of the output audio in Hz. Leave unset for 44100 (48000 for ogg_opus, the only rate ogg_opus supports). one of: `8000`, `16000`, `24000`, `32000`, `44100`, `48000` |
| `output_format` | string |  | Output audio format. one of: `mp3`, `wav`, `pcm`, `ogg_opus`; default `"mp3"` |
| `reference_audios` | array |  | Up to 6 reference audio files or URLs that set timbre or performance (wav or mp3, 2-30 s, up to 15 MB each). With several references, say in the prompt which one each speaker uses, in input order.  |

## Details

Seed Audio 1.5 Text to Audio by ByteDance generates speech, music, and sound effects together from a text prompt, with up to six reference audio clips or one reference image. Speed, pitch, volume, and output format are adjustable.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text prompt. |
| `reference_audios` | array | — | Up to 6 reference clips (wav/mp3, 2-30 s, up to 15 MB each). |
| `image` | file or URL | — | One reference image; cannot be combined with reference audio. |
| `output_format` | `mp3` / `wav` / `pcm` / `ogg_opus` | `mp3` | Output audio format. |
| `sample_rate` | `8000` / `16000` / `24000` / `32000` / `44100` / `48000` | — | Output sample rate in Hz; unset means 44100 (48000 for ogg_opus). |
| `speed` | number 0.5-2 | 1 | 0.5-2x speaking rate. |
| `volume` | number 0.5-2 | 1 | 0.5-2x loudness. |
| `pitch` | integer -12-12 | 0 | Semitones, -12 to 12. |

### Billing

$0.15 per minute of generated audio, prorated by the second. The charge uses the measured output length; the estimate before the run assumes 1 minute.

| Output length | Price |
| --- | --- |
| 30 s | $0.075 |
| 1 min | $0.15 |
| 6 min | $0.90 |

Failed runs are not charged.

### Prompting

- Write the exact lines in quotes and describe the voice, emotion, pace, music, and sound effects around them.
- The prompt must include spoken lines; a request for music or sound effects alone is rejected by the model.
- With several reference audios, say which reference each speaker uses, in input order.
- Output can be up to 6 minutes long.

### Also on SandBase

Related: `bytedance/seed-audio/1.5/video-dubbing`, `bytedance/seed-audio/1.5/video-translation`, `bytedance/seed-audio/1.5/stem-separation`, `bytedance/seed-audio/1.0`, `bytedance/seed-tts/3.0`.

---
Machine-readable: [`catalog/models/bytedance/seed-audio/1.5/text-to-audio.json`](../../../../../catalog/models/bytedance/seed-audio/1.5/text-to-audio.json) · Store page: https://www.sandbase.ai/model/bytedance/seed-audio/1.5/text-to-audio
