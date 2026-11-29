# SAM Audio Span Separate API: pricing, parameters and code examples

`meta/sam-audio/span-separate` · audio model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** async

SAM Audio by Meta isolates a sound using time spans that mark where it occurs, optionally guided by a text description. It returns the isolated target and the residual audio, either full length or trimmed to the spans.

## Pricing

- Depends on parameters (`params.audio`, `params.reranking_candidates`, `usage.duration`).

Formula: `Math.ceil((usage.duration ?? media_duration(params.audio) ?? 600.0) / 30.0) * (0.05 + 0.025 * ((params.reranking_candidates ?? 1) - 1))`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/sam-audio/span-separate", "audio": "https://static.sandbase.ai/examples/38d931dc-f5ca-4f9c-b493-32f6a8a13967/input/e6363ea0-0e26-44b9-80c7-e07770bed5de.mp3", "prompt": "man singing", "spans": [{"end": 10, "include": true, "start": 6}]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/sam-audio/span-separate', {'audio': 'https://static.sandbase.ai/examples/38d931dc-f5ca-4f9c-b493-32f6a8a13967/input/e6363ea0-0e26-44b9-80c7-e07770bed5de.mp3', 'prompt': 'man singing', 'spans': [{'end': 10, 'include': True, 'start': 6}]})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meta/sam-audio/span-separate", {
  "audio": "https://static.sandbase.ai/examples/38d931dc-f5ca-4f9c-b493-32f6a8a13967/input/e6363ea0-0e26-44b9-80c7-e07770bed5de.mp3",
  "prompt": "man singing",
  "spans": [
    {
      "end": 10,
      "include": true,
      "start": 6
    }
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meta/sam-audio/span-separate", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/38d931dc-f5ca-4f9c-b493-32f6a8a13967/input/e6363ea0-0e26-44b9-80c7-e07770bed5de.mp3",
	"prompt": "man singing",
	"spans": []any{map[string]any{
		"end": 10,
		"include": true,
		"start": 6,
	}},
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Audio file or URL to process.  |
| `spans` | array | yes | Time spans where the target sound occurs. Each item has `start` and `end` in seconds and `include` (true to isolate sounds in this span, false to exclude them).  |
| `prompt` | string |  | Optional but recommended text describing the sound to isolate.  |
| `trim_to_span` | boolean |  | Trim the output to the span time range. If false, returns the full audio length with the target isolated throughout. default `false` |
| `output_format` | string |  | Output audio format. one of: `wav`, `mp3`; default `"wav"` |
| `reranking_candidates` | integer |  | Number of candidates to generate and rank (1–7). Higher improves quality but adds $0.025 per 30 s per extra candidate. default `1`; range 1–7 |
| `use_sound_activity_ranking` | boolean |  | Rank reranking candidates by how well their non-silent regions match the spans. Works without a prompt; requires `reranking_candidates` > 1. default `false` |

## Details

SAM Audio isolates a sound from the time spans where it occurs, with an optional text hint, and returns it with the residual track.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to separate. |
| `spans` | array of `{start, end, include}`, required | — | Time ranges in seconds; `include: false` marks ranges to exclude. |
| `prompt` | string | — | Optional hint about the sound. |
| `trim_to_span` | boolean | false | Return only the span range instead of the full length. |
| `use_sound_activity_ranking` | boolean | false | Rank candidates by match to the spans; needs more than one candidate. |
| `reranking_candidates` | integer 1–7 | 1 | Extra candidates improve quality; each adds $0.025 per 30 s. |
| `output_format` | `wav` / `mp3` | `wav` | Output file format. |

### Output

| Field | Notes |
|---|---|
| `url` | Isolated target sound. |
| `residual_url` | Everything else (the input minus the target). |
| `duration` | Output length in seconds. |

### Billing

$0.05 per started 30 seconds of output audio (shorter with `trim_to_span`), plus $0.025 per 30 seconds for each extra reranking candidate. The final charge uses the measured output length; the quote uses the input length (10 minutes if it cannot be read).

| Audio | Price |
|---|---|
| 30 s, 1 candidate | $0.05 |
| 2 min, 1 candidate | $0.20 |
| 2 min, 3 candidates | $0.40 |

Failed runs are not charged.

### Prompting

- Mark a span where the target is clearly audible; add a short prompt such as `dog barking` for better results.

### Also on SandBase

Related: `meta/sam-audio/separate`, `meta/sam-audio/visual-separate`.

---
Machine-readable: [`catalog/models/meta/sam-audio/span-separate.json`](../../../../catalog/models/meta/sam-audio/span-separate.json) · Store page: https://www.sandbase.ai/model/meta/sam-audio/span-separate
