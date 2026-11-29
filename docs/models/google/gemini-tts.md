# Gemini 2.5 TTS API: pricing, parameters and code examples

`google/gemini-tts` · audio model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.01 per run, depending on parameters · **Modes:** async

Gemini 2.5 TTS by Google turns text into expressive speech with 30 voices, single- or multi-speaker dialogue, and natural-language style control in 80+ languages, using the Flash or Pro TTS model.

## Pricing

- Depends on parameters (`params.prompt`, `params.tts_model`).

| parameters | USD |
|---|---|
| tts_model="gemini-2.5-flash-tts" | 0.01 |
| tts_model="gemini-2.5-pro-tts" | 0.01 |

Formula: `Math.max(0.01, len(params.prompt ?? "") / 1000 * ((params.tts_model ?? "gemini-2.5-flash-tts") == "gemini-2.5-pro-tts" ? 0.04 : 0.02))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-tts", "prompt": "Host: Welcome back to AI Frontiers, the podcast where we explore the latest breakthroughs in artificial intelligence. Today we have a very special guest. Doctor Chen, thank you for joining us!\nDrChen: Thanks for having me! I'\''m excited to be here.\nHost: So, let'\''s dive right in. Your recent paper on neural architecture search has been making waves. Can you tell our listeners what inspired this research?\nDrChen: Absolutely. It all started when we noticed that most existing approaches were optimizing for the wrong metrics. We asked ourselves, what if we could let the model design itself?"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-tts', {'prompt': "Host: Welcome back to AI Frontiers, the podcast where we explore the latest breakthroughs in artificial intelligence. Today we have a very special guest. Doctor Chen, thank you for joining us!\nDrChen: Thanks for having me! I'm excited to be here.\nHost: So, let's dive right in. Your recent paper on neural architecture search has been making waves. Can you tell our listeners what inspired this research?\nDrChen: Absolutely. It all started when we noticed that most existing approaches were optimizing for the wrong metrics. We asked ourselves, what if we could let the model design itself?"})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/gemini-tts", {
  "prompt": "Host: Welcome back to AI Frontiers, the podcast where we explore the latest breakthroughs in artificial intelligence. Today we have a very special guest. Doctor Chen, thank you for joining us!\nDrChen: Thanks for having me! I'm excited to be here.\nHost: So, let's dive right in. Your recent paper on neural architecture search has been making waves. Can you tell our listeners what inspired this research?\nDrChen: Absolutely. It all started when we noticed that most existing approaches were optimizing for the wrong metrics. We asked ourselves, what if we could let the model design itself?"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/gemini-tts", sandbase.Params{
	"prompt": "Host: Welcome back to AI Frontiers, the podcast where we explore the latest breakthroughs in artificial intelligence. Today we have a very special guest. Doctor Chen, thank you for joining us!\nDrChen: Thanks for having me! I'm excited to be here.\nHost: So, let's dive right in. Your recent paper on neural architecture search has been making waves. Can you tell our listeners what inspired this research?\nDrChen: Absolutely. It all started when we noticed that most existing approaches were optimizing for the wrong metrics. We asked ourselves, what if we could let the model design itself?",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `voice` | string |  | Voice preset for single-speaker synthesis; ignored when speakers is set. Popular: Kore (firm female), Puck (upbeat male), Charon (calm male), Zephyr (bright female), Aoede (warm female). one of: `Achernar`, `Achird`, `Algenib`, `Algieba`, `Alnilam`, `Aoede`, `Autonoe`, `Callirrhoe`, `Charon`, `Despina`, `Enceladus`, `Erinome` …; default `"Kore"` |
| `prompt` | string | yes | Text to speak, up to 50,000 characters. Inline delivery cues work (e.g. 'Say cheerfully: Have a wonderful day!', [whispering], [slowly]). For multi-speaker synthesis, prefix lines with the speaker aliases defined in…  |
| `language` | string |  | Language to speak. Omit it to detect the language from the text. one of: `Arabic (Egypt)`, `Bangla (Bangladesh)`, `Dutch (Netherlands)`, `English (India)`, `English (US)`, `French (France)`, `German (Germany)`, `Hindi (India)`, `Indonesian (Indonesia)`, `Italian (Italy)`, `Japanese (Japan)`, `Korean (South Korea)` … |
| `speakers` | array |  | Multi-speaker configuration. Each entry maps a speaker alias used in the prompt to a voice preset.  |
| `tts_model` | string |  | gemini-2.5-flash-tts: low latency and lower cost. gemini-2.5-pro-tts: highest quality, for podcasts, audiobooks, and other structured long-form speech. one of: `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`; default `"gemini-2.5-flash-tts"` |
| `output_format` | string |  | mp3: compressed (recommended). wav: 24 kHz 16-bit mono PCM. ogg_opus: Opus in an Ogg container. one of: `wav`, `mp3`, `ogg_opus`; default `"mp3"` |
| `style_instructions` | string |  | Optional style and delivery instructions prepended to the prompt: tone, accent, pace, emotion.  |

## Details

Gemini 2.5 TTS speaks text with 30 preset voices, supports two-speaker dialogue and natural-language style direction, and covers 80+ languages. Choose Flash for speed or Pro for the highest quality.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text to speak, up to 50,000 characters; inline cues such as `[whispering]` work. |
| `tts_model` | `gemini-2.5-flash-tts` / `gemini-2.5-pro-tts` | `gemini-2.5-flash-tts` | Flash is faster and cheaper; Pro has the best quality. |
| `voice` | string | `Kore` | Single-speaker voice preset; ignored when `speakers` is set. See the schema for supported values. |
| `style_instructions` | string | — | Tone, accent, pace, or emotion, up to 4,000 characters. |
| `speakers` | array of `{speaker_id, voice}` | — | Multi-speaker setup; prefix prompt lines with each `speaker_id`. |
| `language` | string | — | Language to speak; omit to auto-detect. See the schema for supported values. |
| `output_format` | `wav` / `mp3` / `ogg_opus` | `mp3` | Audio file format. |

### Billing

$0.02 per 1,000 characters of `prompt` with Flash, $0.04 with Pro, billed per character with a $0.01 minimum per request.

| Text | Flash | Pro |
|---|---|---|
| 200 characters | $0.01 | $0.01 |
| 1,000 characters | $0.02 | $0.04 |
| 10,000 characters | $0.20 | $0.40 |

Failed runs are not charged.

### Prompting

- Put stable style direction in `style_instructions` and keep `prompt` for the words to speak.
- For dialogue, define each speaker in `speakers` and start every line with `Alias:`.

---
Machine-readable: [`catalog/models/google/gemini-tts.json`](../../../catalog/models/google/gemini-tts.json) · Store page: https://www.sandbase.ai/model/google/gemini-tts
