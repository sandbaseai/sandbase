# Lyria 4 API: pricing, parameters and code examples

`google/lyria-4` · audio model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0 input / $0 output per 1M tokens · **Modes:** async

Lyria 4 is Google DeepMind's music generation model, released on December 15, 2026. It writes full songs from 45 seconds to 5 minutes, with verses, choruses, bridges, vocals and lyrics, as 48 kHz stereo audio from a text prompt.

## Pricing

- Input **$0** / output **$0** per 1M tokens (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/lyria-4", "prompt": "A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/lyria-4', {'prompt': 'A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/lyria-4", {
  "prompt": "A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/lyria-4", sandbase.Params{
	"prompt": "A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | The text prompt describing the song: genre, mood, instrumentation, tempo, vocals, lyrics and structure. Use duration hints (e.g. 'a 3-minute track', 45 seconds to 5 minutes) or section markers like '[0:00-0:30] Intro:…  |

## Details

Lyria 4 is Google DeepMind's music model for full songs from 45 seconds to 5 minutes: verses, choruses, and bridges with vocals and lyrics, rendered as 48 kHz stereo audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Genre, mood, instruments, tempo, vocals, lyrics, and structure. Up to 5,000 characters. |

### Prompting

- Say the length you want (45 seconds to 5 minutes), or lay out sections with timestamps such as `[0:00-0:20] Intro: soft piano`.
- Put lyrics in the prompt to have them sung; otherwise the model writes its own.
- Name instruments, tempo (BPM), and vocal style for more control.

### Billing

$0.10 per song, whatever its length. Failed runs are not charged.

### Also on SandBase

Related: `google/lyria-3.5`, `google/lyria-3-pro-preview`.

---
Machine-readable: [`catalog/models/google/lyria-4.json`](../../../catalog/models/google/lyria-4.json) · Store page: https://www.sandbase.ai/model/google/lyria-4
