# Qwen Audio 3.1 TTS Plus API: pricing, parameters and code examples

`alibaba/qwen-audio-3.1-tts/plus` · audio model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0 per run, depending on parameters · **Modes:** async

Qwen Audio 3.1 TTS Plus by Alibaba is the high-fidelity tier for brand voices, dubbing and audio content. It reads text in 37 languages and Chinese dialects with four premium Mandarin voices and follows natural-language instructions for emotion, pace and role.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0 |

Formula: `len(params.text ?? "") / 1000 * 0.03`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen-audio-3.1-tts/plus", "text": "Hello! This is Qwen Audio 3.1 speaking on SandBase."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/qwen-audio-3.1-tts/plus', {'text': 'Hello! This is Qwen Audio 3.1 speaking on SandBase.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/qwen-audio-3.1-tts/plus", {
  "text": "Hello! This is Qwen Audio 3.1 speaking on SandBase."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/qwen-audio-3.1-tts/plus", sandbase.Params{
	"text": "Hello! This is Qwen Audio 3.1 speaking on SandBase.",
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
| `voice` | string |  | Preset voice. See the [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts). Plus offers four premium Mandarin voices. one of: `longanhuan_v3.1`, `longanlingxin_v3.1`, `longanfengyue_v3.1`, `xunanchuan_v3.1`; default `"longanhuan_v3.1"` |
| `language` | string |  | Language of the text. `Auto` lets the model detect it; set it when numbers, abbreviations or a less common language are read wrongly. For Chinese dialects such as Cantonese or Sichuanese, describe the dialect in… one of: `Auto`, `Chinese`, `English`, `French`, `German`, `Japanese`, `Korean`, `Russian`, `Portuguese`, `Thai`, `Indonesian`, `Vietnamese` …; default `"Auto"` |
| `instruction` | string |  | Optional natural-language direction for dialect, emotion, pace or role, for example `Speak gently at a slower pace` or `用粤语说`.  |

## Details

Alibaba Qwen Audio 3.1 TTS Plus reads up to 20,000 characters of text per request. It is the high-fidelity tier for brand voices, dubbing and audio content, with four premium Mandarin voices, and it follows natural-language instructions for dialect, emotion, pace and role.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak, up to 20,000 characters. |
| `voice` | string | `longanhuan_v3.1` | One of 4 preset voices. See the schema for supported values. |
| `language` | `Auto` / `Chinese` / `English` / `French` / `German` / `Japanese` / `Korean` / `Russian` / `Portuguese` / `Thai` / `Indonesian` / `Vietnamese` / `Spanish` / `Italian` / `Malay` / `Filipino` / `Arabic` | `Auto` | `Auto` detects the language; set it when numbers, abbreviations or a less common language are read wrongly. |
| `instruction` | string | — | Optional direction such as `Speak gently at a slower pace` or `用粤语说`, up to 1,000 characters. |
### Billing
$0.03 per 1,000 characters of input text, billed per character.
| Text | Price |
|---|---|
| 200 characters | $0.006 |
| 1,000 characters | $0.03 |
| 10,000 characters | $0.30 |
Failed runs are not charged.
### Prompting
- Put dialects (Cantonese, Sichuanese, Shanghainese and others) in `instruction`; `language` takes only the listed languages.
- Do not repeat the `language` value in `instruction`.
### Also on SandBase
Related: `alibaba/qwen-audio-3.1-tts/flash`, `alibaba/qwen-audio-3-tts`, `alibaba/qwen-3-tts/1.7b`.

---
Machine-readable: [`catalog/models/alibaba/qwen-audio-3.1-tts/plus.json`](../../../../catalog/models/alibaba/qwen-audio-3.1-tts/plus.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen-audio-3.1-tts/plus
