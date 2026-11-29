# DeepFilterNet 3 API: pricing, parameters and code examples

`sandbase-ai/deepfilternet-3` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** async

DeepFilterNet 3 enhances speech recordings by removing background noise and upsampling the result to 48 kHz. It suits voice-overs, interviews and calls recorded in noisy places.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) * 0.001`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/deepfilternet-3", "audio": "https://static.sandbase.ai/examples/4976c0f1-b2e7-4876-835e-b1e5e9fcea04/input/2a35ef4e-7103-4e13-8b4d-eec32b10b8db.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/deepfilternet-3', {'audio': 'https://static.sandbase.ai/examples/4976c0f1-b2e7-4876-835e-b1e5e9fcea04/input/2a35ef4e-7103-4e13-8b4d-eec32b10b8db.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/deepfilternet-3", {
  "audio": "https://static.sandbase.ai/examples/4976c0f1-b2e7-4876-835e-b1e5e9fcea04/input/2a35ef4e-7103-4e13-8b4d-eec32b10b8db.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/deepfilternet-3", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/4976c0f1-b2e7-4876-835e-b1e5e9fcea04/input/2a35ef4e-7103-4e13-8b4d-eec32b10b8db.mp3",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Speech audio file or URL to enhance.  |
| `output_format` | string |  | Format of the output audio. one of: `mp3`, `aac`, `m4a`, `ogg`, `opus`, `flac`, `wav`; default `"mp3"` |

## Details

DeepFilterNet 3 removes background noise from speech and upsamples it to 48 kHz.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Noisy speech recording. |
| `output_format` | `mp3` / `aac` / `m4a` / `ogg` / `opus` / `flac` / `wav` | `mp3` | Output file format. |

### Billing

$0.001 per second of input audio ($0.06 per minute), billed per started second of the measured length. If the length cannot be read, the quote assumes 10 minutes.

| Audio | Price |
|---|---|
| 10 s | $0.01 |
| 1 min | $0.06 |
| 10 min | $0.60 |

Failed runs are not charged.

### Also on SandBase

Related: `veed/clean-audio`.

---
Machine-readable: [`catalog/models/sandbase-ai/deepfilternet-3.json`](../../../catalog/models/sandbase-ai/deepfilternet-3.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/deepfilternet-3
