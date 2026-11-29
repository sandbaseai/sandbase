# SAM Audio Separate API: pricing, parameters and code examples

`meta/sam-audio/separate` · audio model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** async

SAM Audio by Meta isolates any sound in a recording from a text description, such as a voice, an instrument or a dog barking. It returns the isolated target and the residual audio as separate files.

## Pricing

- Depends on parameters (`params.audio`, `params.reranking_candidates`, `usage.duration`).

Formula: `Math.ceil((usage.duration ?? media_duration(params.audio) ?? 600.0) / 30.0) * (0.05 + 0.025 * ((params.reranking_candidates ?? 1) - 1))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/sam-audio/separate", "audio": "https://static.sandbase.ai/examples/f8fec3d8-ddfe-43e2-98e6-d035d04578a2/input/3d1c2154-d87f-4d9f-b273-269231966b85.wav", "prompt": "piano playing"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/sam-audio/separate', {'audio': 'https://static.sandbase.ai/examples/f8fec3d8-ddfe-43e2-98e6-d035d04578a2/input/3d1c2154-d87f-4d9f-b273-269231966b85.wav', 'prompt': 'piano playing'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/sam-audio/separate", {
  "audio": "https://static.sandbase.ai/examples/f8fec3d8-ddfe-43e2-98e6-d035d04578a2/input/3d1c2154-d87f-4d9f-b273-269231966b85.wav",
  "prompt": "piano playing"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/sam-audio/separate", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/f8fec3d8-ddfe-43e2-98e6-d035d04578a2/input/3d1c2154-d87f-4d9f-b273-269231966b85.wav",
	"prompt": "piano playing",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Audio file or URL to process (WAV, MP3, FLAC).  |
| `prompt` | string | yes | Text describing the sound to isolate.  |
| `output_format` | string |  | Output audio format. one of: `wav`, `mp3`; default `"wav"` |
| `predict_spans` | boolean |  | Automatically predict the time spans where the target sound occurs. default `false` |
| `reranking_candidates` | integer |  | Number of candidates to generate and rank (1–7). Higher improves quality but adds $0.025 per 30 s per extra candidate. default `1`; range 1–7 |

## Details

SAM Audio isolates any sound you describe in text and returns it with the residual track.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to separate (WAV, MP3, FLAC). |
| `prompt` | string, required | — | Sound to isolate. |
| `predict_spans` | boolean | false | Detect where the target sound occurs before separating. |
| `reranking_candidates` | integer 1–7 | 1 | Extra candidates improve quality; each adds $0.025 per 30 s. |
| `output_format` | `wav` / `mp3` | `wav` | Output file format. |

### Output

| Field | Notes |
|---|---|
| `url` | Isolated target sound. |
| `residual_url` | Everything else (the input minus the target). |
| `duration` | Output length in seconds. |

### Billing

$0.05 per started 30 seconds of output audio, plus $0.025 per 30 seconds for each extra reranking candidate. The final charge uses the measured output length; the quote uses the input length (10 minutes if it cannot be read).

| Audio | Price |
|---|---|
| 30 s, 1 candidate | $0.05 |
| 2 min, 1 candidate | $0.20 |
| 2 min, 3 candidates | $0.40 |

Failed runs are not charged.

### Prompting

- Name the sound plainly, for example `man singing` or `dog barking`.

### Also on SandBase

Related: `meta/sam-audio/span-separate`, `meta/sam-audio/visual-separate`.

---
Machine-readable: [`catalog/models/meta/sam-audio/separate.json`](../../../../catalog/models/meta/sam-audio/separate.json) · Store page: https://www.sandbase.ai/model/meta/sam-audio/separate
