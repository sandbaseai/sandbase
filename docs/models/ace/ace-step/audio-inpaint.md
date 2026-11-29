# ACE-Step Audio Inpaint API: pricing, parameters and code examples

`ace/ace-step/audio-inpaint` · audio model · ACE Studio · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.012 per call · **Modes:** async

ACE-Step Audio Inpaint regenerates a chosen time range inside an existing song from genre tags and lyrics, keeping the surrounding audio as context.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 240.0) * 0.0002`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step/audio-inpaint", "audio": "https://static.sandbase.ai/examples/96ed8d27-2bd2-455a-bc8c-239fcfc18ee3/input/7dad0043-d985-43ff-8de0-b57594cc008c.wav", "end_time": 30, "start_time": 0, "tags": "lofi, hiphop, drum and bass, trap, chill"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ace/ace-step/audio-inpaint', {'audio': 'https://static.sandbase.ai/examples/96ed8d27-2bd2-455a-bc8c-239fcfc18ee3/input/7dad0043-d985-43ff-8de0-b57594cc008c.wav', 'end_time': 30, 'start_time': 0, 'tags': 'lofi, hiphop, drum and bass, trap, chill'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ace/ace-step/audio-inpaint", {
  "audio": "https://static.sandbase.ai/examples/96ed8d27-2bd2-455a-bc8c-239fcfc18ee3/input/7dad0043-d985-43ff-8de0-b57594cc008c.wav",
  "end_time": 30,
  "start_time": 0,
  "tags": "lofi, hiphop, drum and bass, trap, chill"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ace/ace-step/audio-inpaint", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/96ed8d27-2bd2-455a-bc8c-239fcfc18ee3/input/7dad0043-d985-43ff-8de0-b57594cc008c.wav",
	"end_time": 30,
	"start_time": 0,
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
| `audio` | string | yes | Source song file or URL to inpaint.  |
| `lyrics` | string |  | Lyrics to sing. Leave empty or use [inst] / [instrumental] for no vocals. Use structure tags such as [verse], [chorus], and [bridge]. default `""` |
| `end_time` | number |  | End of the region to regenerate, in seconds. default `30`; range 0–240 |
| `variance` | number |  | How far the new region may depart from the original (0–1). Higher values give more varied results. default `0.5`; range 0–1 |
| `start_time` | number |  | Start of the region to regenerate, in seconds. default `0`; range 0–240 |
| `end_time_relative_to` | string |  | Whether end_time counts from the start or the end of the audio. one of: `start`, `end`; default `"start"` |
| `start_time_relative_to` | string |  | Whether start_time counts from the start or the end of the audio. one of: `start`, `end`; default `"start"` |

## Details

ACE-Step Audio Inpaint rewrites one time range of a song from tags and lyrics and keeps the rest.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Source song. |
| `tags` | string, required | — | Style for the new region. |
| `lyrics` | string | `""` | Lyrics for the new region. |
| `start_time` | number 0–240 | 0 | Region start in seconds. |
| `end_time` | number 0–240 | 30 | Region end in seconds. |
| `start_time_relative_to` | `start` / `end` | `start` | Count `start_time` from the start or the end. |
| `end_time_relative_to` | `start` / `end` | `start` | Count `end_time` from the start or the end. |
| `variance` | number 0–1 | 0.5 | Higher gives more change. |
| `seed` | integer | random | Fix it to compare changes. |

### Output

| Field | Notes |
|---|---|
| `url` | WAV file. |
| `tags` | Genre tags used. |
| `lyrics` | Lyrics used. |
| `seed` | Seed used; pass it back to reproduce. |

### Billing

$0.0002 per second of generated audio. The quote uses the source audio length; the final charge uses the output length.

| Length | Price |
|---|---|
| 30 s | $0.006 |
| 60 s | $0.012 |
| 240 s | $0.048 |

Failed runs are not charged.

### Prompting

- Keep the region short and the tags close to the source so the edges blend.

### Also on SandBase

Related: `ace/ace-step`, `ace/ace-step/prompt-to-audio`, `ace/ace-step/audio-to-audio`, `ace/ace-step/audio-outpaint`.

---
Machine-readable: [`catalog/models/ace/ace-step/audio-inpaint.json`](../../../../catalog/models/ace/ace-step/audio-inpaint.json) · Store page: https://www.sandbase.ai/model/ace/ace-step/audio-inpaint
