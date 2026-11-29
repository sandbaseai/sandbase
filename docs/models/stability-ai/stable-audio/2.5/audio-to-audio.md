# Stable Audio 2.5 Audio to Audio API: pricing, parameters and code examples

`stability-ai/stable-audio/2.5/audio-to-audio` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** async

Stable Audio 2.5 Audio to Audio by Stability AI transforms an existing clip into new music or sound guided by a text prompt, with a strength control that sets how far it moves from the source.

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/2.5/audio-to-audio", "audio": "https://static.sandbase.ai/examples/8941ef1e-5a34-4335-ac57-282ce1d36048/input/772c1c3b-ee37-48ce-b0fa-ffba0f0f108f.wav", "duration": 45, "prompt": "Post rock, guitars, bass, strings, euphoric, up-lifting, moody, flowing, raw, epic"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/2.5/audio-to-audio', {'audio': 'https://static.sandbase.ai/examples/8941ef1e-5a34-4335-ac57-282ce1d36048/input/772c1c3b-ee37-48ce-b0fa-ffba0f0f108f.wav', 'duration': 45, 'prompt': 'Post rock, guitars, bass, strings, euphoric, up-lifting, moody, flowing, raw, epic'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stability-ai/stable-audio/2.5/audio-to-audio", {
  "audio": "https://static.sandbase.ai/examples/8941ef1e-5a34-4335-ac57-282ce1d36048/input/772c1c3b-ee37-48ce-b0fa-ffba0f0f108f.wav",
  "duration": 45,
  "prompt": "Post rock, guitars, bass, strings, euphoric, up-lifting, moody, flowing, raw, epic"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stability-ai/stable-audio/2.5/audio-to-audio", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/8941ef1e-5a34-4335-ac57-282ce1d36048/input/772c1c3b-ee37-48ce-b0fa-ffba0f0f108f.wav",
	"duration": 45,
	"prompt": "Post rock, guitars, bass, strings, euphoric, up-lifting, moody, flowing, raw, epic",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible outputs.  |
| `audio` | string | yes | Source audio file or URL to transform.  |
| `prompt` | string | yes | Text description of how the source audio should be transformed.  |
| `duration` | integer |  | Length of the generated audio in seconds (1–190). Defaults to the length of the source audio. range 1–190 |
| `strength` | number |  | How much the output may differ from the source audio (0.01–1). Values near 0 keep the input; 1 ignores it. default `0.8`; range 0.01–1 |

## Details

Reworks a source clip into new audio from a prompt, with up to 190 seconds of output.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of how the source audio should be transformed. |
| `audio` | audio file or URL, required | — | Source audio file or URL to transform. |
| `strength` | number 0.01–1 | 0.8 | Edit strength: near 0 keeps the source, 1 ignores it. |
| `duration` | integer 1–190 | — | Length of the generated audio in seconds (1–190). Defaults to the length of the source audio. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.20 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.20 |
| 10 tracks | $2.00 |

Failed runs are not charged.

### Prompting

- Describe the target style; lower `strength` (around 0.5) to keep more of the source rhythm and melody.

### Also on SandBase

Related: `stability-ai/stable-audio/2.5/text-to-audio`, `stability-ai/stable-audio/2.5/inpaint`, `stability-ai/stable-audio/3/medium/audio-to-audio`.

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/2.5/audio-to-audio.json`](../../../../../catalog/models/stability-ai/stable-audio/2.5/audio-to-audio.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/2.5/audio-to-audio
