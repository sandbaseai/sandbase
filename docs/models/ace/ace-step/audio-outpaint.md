# ACE-Step Audio Outpaint API: pricing, parameters and code examples

`ace/ace-step/audio-outpaint` · audio model · ACE Studio · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.018 per call · **Modes:** async

ACE-Step Audio Outpaint extends an existing song before its start, after its end, or both, generating up to 107 seconds on each side from genre tags and lyrics.

## Pricing

- Depends on parameters (`params.audio`, `params.extend_after_duration`, `params.extend_before_duration`, `usage.duration`).

Formula: `(usage.duration ?? ((media_duration(params.audio) ?? 240.0) + (params.extend_before_duration ?? 0.0) + (params.extend_after_duration ?? 30.0))) * 0.0002`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step/audio-outpaint", "audio": "https://static.sandbase.ai/examples/40aff454-0e6a-4fe3-99ea-dc995cfea53a/input/ec03219a-54d2-4a3e-b728-b69b19f2cf78.wav", "extend_after_duration": 30, "tags": "lofi, hiphop, drum and bass, trap, chill"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ace/ace-step/audio-outpaint', {'audio': 'https://static.sandbase.ai/examples/40aff454-0e6a-4fe3-99ea-dc995cfea53a/input/ec03219a-54d2-4a3e-b728-b69b19f2cf78.wav', 'extend_after_duration': 30, 'tags': 'lofi, hiphop, drum and bass, trap, chill'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ace/ace-step/audio-outpaint", {
  "audio": "https://static.sandbase.ai/examples/40aff454-0e6a-4fe3-99ea-dc995cfea53a/input/ec03219a-54d2-4a3e-b728-b69b19f2cf78.wav",
  "extend_after_duration": 30,
  "tags": "lofi, hiphop, drum and bass, trap, chill"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ace/ace-step/audio-outpaint", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/40aff454-0e6a-4fe3-99ea-dc995cfea53a/input/ec03219a-54d2-4a3e-b728-b69b19f2cf78.wav",
	"extend_after_duration": 30,
	"tags": "lofi, hiphop, drum and bass, trap, chill",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible results. Leave empty for a random seed.  |
| `tags` | string | yes | Comma-separated genre and style tags that control the generated audio.  |
| `audio` | string | yes | Source song file or URL to extend.  |
| `lyrics` | string |  | Lyrics to sing. Leave empty or use [inst] / [instrumental] for no vocals. Use structure tags such as [verse], [chorus], and [bridge]. default `""` |
| `extend_after_duration` | number |  | Seconds of new audio to add after the end (0–107). default `30`; range 0–107 |
| `extend_before_duration` | number |  | Seconds of new audio to add before the start (0–107). default `0`; range 0–107 |

## Details

ACE-Step Audio Outpaint adds new music before and/or after a song, up to 107 seconds on each side.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Source song. |
| `tags` | string, required | — | Style for the new parts. |
| `lyrics` | string | `""` | Lyrics for the new parts. |
| `extend_before_duration` | number 0–107 | 0 | Seconds to add at the start. |
| `extend_after_duration` | number 0–107 | 30 | Seconds to add at the end. |
| `seed` | integer | random | Fix it to compare changes. |

### Output

| Field | Notes |
|---|---|
| `url` | WAV file. |
| `tags` | Genre tags used. |
| `lyrics` | Lyrics used. |
| `seed` | Seed used; pass it back to reproduce. |

### Billing

$0.0002 per second of generated audio. The quote assumes the output is the source plus the added seconds; the final charge uses the output length.

| Source + added | Price |
|---|---|
| 60 s + 30 s | $0.018 |
| 120 s + 60 s | $0.036 |
| 30 s + 214 s | $0.0488 |

Failed runs are not charged.

### Prompting

- Use tags close to the source so the new parts match.

### Also on SandBase

Related: `ace/ace-step`, `ace/ace-step/prompt-to-audio`, `ace/ace-step/audio-to-audio`, `ace/ace-step/audio-inpaint`.

---
Machine-readable: [`catalog/models/ace/ace-step/audio-outpaint.json`](../../../../catalog/models/ace/ace-step/audio-outpaint.json) · Store page: https://www.sandbase.ai/model/ace/ace-step/audio-outpaint
