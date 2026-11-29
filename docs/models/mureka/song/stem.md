# Mureka Stem Separation API: pricing, parameters and code examples

`mureka/song/stem` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.09 to $1.05 per run, depending on parameters · **Modes:** async

Mureka Stem Separation splits a song into separate vocal and instrument stems and returns them as a ZIP archive, with MIDI stems on supported separation models.

## Pricing

- Depends on parameters (`params.stem_model`).

| parameters | USD |
|---|---|
| stem_model="audio-separation-1" | 0.09 |
| stem_model="audio-separation-2" | 1.05 |
| stem_model="audio-separation-3" | 0.2 |

Formula: `((params.stem_model ?? "audio-separation-3") == "audio-separation-1" ? 0.09 : ((params.stem_model ?? "audio-separation-3") == "audio-separation-2" ? 1.05 : 0.2))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/stem", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/stem', {'audio': '<audio>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/song/stem", {
  "audio": "<audio>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/song/stem", sandbase.Params{
	"audio": "<audio>",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | MP3 or M4A song file or URL to separate, up to 10 MB.  |
| `stem_model` | string |  | Separation model. It decides the available stems, MIDI output and price. one of: `audio-separation-1`, `audio-separation-2`, `audio-separation-3`; default `"audio-separation-3"` |

## Details

Mureka Stem Separation splits an MP3 or M4A song (up to 10 MB) into stems; the available stems and MIDI output depend on `stem_model`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | MP3 or M4A, up to 10 MB. |
| `stem_model` | `audio-separation-1` / `audio-separation-2` / `audio-separation-3` | `audio-separation-3` | Decides stems, MIDI output and price. |

### Output

- `url`: ZIP archive of the separated audio stems.
- `midi_url`: ZIP archive of MIDI stems, when available.

### Billing

Charged per separated song; the price depends on `stem_model`.

| Stem model | Price |
|---|---|
| `audio-separation-1` | $0.09 |
| `audio-separation-3` (default) | $0.20 |
| `audio-separation-2` | $1.05 |

Failed runs are not charged.

### Also on SandBase

Related: `mureka/8/track`.

---
Machine-readable: [`catalog/models/mureka/song/stem.json`](../../../../catalog/models/mureka/song/stem.json) · Store page: https://www.sandbase.ai/model/mureka/song/stem
