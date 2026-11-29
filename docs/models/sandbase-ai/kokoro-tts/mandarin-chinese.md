# Kokoro TTS Mandarin Chinese API: pricing, parameters and code examples

`sandbase-ai/kokoro-tts/mandarin-chinese` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0006 per run, depending on parameters · **Modes:** async

Kokoro TTS Mandarin Chinese is a lightweight, fast text-to-speech model that reads Mandarin Chinese text with natural intonation using 8 preset voices and adjustable speed.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.0006 |

Formula: `len(params.text ?? "") / 1000 * 0.02`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/kokoro-tts/mandarin-chinese", "text": "每一个伟大的旅程，都始于勇敢迈出的第一步。加油，你可以做到！", "voice": "zf_xiaobei"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/kokoro-tts/mandarin-chinese', {'text': '每一个伟大的旅程，都始于勇敢迈出的第一步。加油，你可以做到！', 'voice': 'zf_xiaobei'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/kokoro-tts/mandarin-chinese", {
  "text": "每一个伟大的旅程，都始于勇敢迈出的第一步。加油，你可以做到！",
  "voice": "zf_xiaobei"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/kokoro-tts/mandarin-chinese", sandbase.Params{
	"text": "每一个伟大的旅程，都始于勇敢迈出的第一步。加油，你可以做到！",
	"voice": "zf_xiaobei",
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
| `speed` | number |  | Speed of the generated audio. 1.0 is normal speed. default `1`; range 0.1–5 |
| `voice` | string |  | Voice ID for the desired voice. one of: `zf_xiaobei`, `zf_xiaoni`, `zf_xiaoxiao`, `zf_xiaoyi`, `zm_yunjian`, `zm_yunxi`, `zm_yunxia`, `zm_yunyang`; default `"zf_xiaobei"` |

## Details

Kokoro TTS Mandarin Chinese is a lightweight 82M-parameter model that reads Mandarin Chinese text quickly with 8 preset voices and adjustable speed.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | `zf_xiaobei` / `zf_xiaoni` / `zf_xiaoxiao` / `zf_xiaoyi` / `zm_yunjian` / `zm_yunxi` / `zm_yunxia` / `zm_yunyang` | `zf_xiaobei` | Preset voice (f = female, m = male). |
| `speed` | number 0.1–5 | 1 | 0.1–5× speaking rate. |

### Billing

$0.02 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.004 |
| 1,000 characters | $0.02 |
| 5,000 characters | $0.10 |

Failed runs are not charged.

### Prompting

- Use punctuation to control pauses; spell out numbers for exact pronunciation.

### Also on SandBase

Related: `sandbase-ai/kokoro-tts`, `sandbase-ai/kokoro-tts/british-english`, `sandbase-ai/kokoro-tts/brazilian-portuguese`, `sandbase-ai/kokoro-tts/french`.

---
Machine-readable: [`catalog/models/sandbase-ai/kokoro-tts/mandarin-chinese.json`](../../../../catalog/models/sandbase-ai/kokoro-tts/mandarin-chinese.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/kokoro-tts/mandarin-chinese
