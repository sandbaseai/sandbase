# Demucs API: pricing, parameters and code examples

`meta/demucs` · audio model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.042 per call · **Modes:** async

Demucs by Meta separates a song into vocals, drums, bass, and other stems, plus guitar and piano with the 6-stem htdemucs_6s model, and returns each stem as its own audio file.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `Math.ceil(usage.duration ?? media_duration(params.audio) ?? 600.0) * 0.0007`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/demucs", "audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/demucs', {'audio': 'https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/demucs", {
  "audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/demucs", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Song file or URL to separate into stems.  |
| `output_format` | string |  | Audio format of the separated stems. one of: `wav`, `mp3`; default `"mp3"` |
| `separation_model` | string |  | Demucs model used for separation. Only htdemucs_6s returns guitar and piano stems. one of: `htdemucs`, `htdemucs_ft`, `htdemucs_6s`, `hdemucs_mmi`, `mdx`, `mdx_extra`, `mdx_q`, `mdx_extra_q`; default `"htdemucs_6s"` |

## Details

Demucs by Meta splits a song into separate stems: vocals, drums, bass, and other, plus guitar and piano with `htdemucs_6s`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Song to separate. |
| `separation_model` | `htdemucs` / `htdemucs_ft` / `htdemucs_6s` / `hdemucs_mmi` / `mdx` / `mdx_extra` / `mdx_q` / `mdx_extra_q` | `htdemucs_6s` | Demucs variant; `htdemucs_6s` adds guitar and piano. |
| `output_format` | `wav` / `mp3` | `mp3` | Format of each stem. |

### Output

| Field | Notes |
|---|---|
| `url` | Vocals stem. |
| `drums_url` | Drums stem. |
| `bass_url` | Bass stem. |
| `other_url` | Everything else. |
| `guitar_url` | Guitar stem (`htdemucs_6s` only). |
| `piano_url` | Piano stem (`htdemucs_6s` only). |

### Billing

$0.0007 per started second of input audio. The quote uses the measured audio length.

| Audio | Price |
|---|---|
| 1 min | $0.042 |
| 3 min | $0.126 |
| 10 min | $0.42 |

Failed runs are not charged.

### Also on SandBase

Related: `meta/sam-audio/separate`.

---
Machine-readable: [`catalog/models/meta/demucs.json`](../../../catalog/models/meta/demucs.json) · Store page: https://www.sandbase.ai/model/meta/demucs
