# Mureka Lyrics Recognition API: pricing, parameters and code examples

`mureka/song/recognize` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.015 per run, depending on parameters · **Modes:** async

Mureka Lyrics Recognition analyzes an uploaded song and returns its duration and the recognized lyrics with timing.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015 |

Formula: `0.015`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/recognize", "upload_audio_id": "<upload_audio_id>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/recognize', {'upload_audio_id': '<upload_audio_id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/song/recognize", {
  "upload_audio_id": "<upload_audio_id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/song/recognize", sandbase.Params{
	"upload_audio_id": "<upload_audio_id>",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upload_audio_id` | string | yes | ID returned by `mureka/files/upload` with purpose `audio`.  |

## Details

Mureka Lyrics Recognition returns the duration and timed lyrics of a song uploaded through `mureka/files/upload`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `upload_audio_id` | string, required | — | From `mureka/files/upload` (purpose `audio`). |

### Output

- `duration`: song length in milliseconds.
- `lyrics_sections`: recognized lyric sections with line and word timing (milliseconds), when available.

### Billing

$0.015 per recognized song.

| Request | Price |
|---|---|
| One song | $0.015 |
| 100 songs | $1.50 |

Failed runs are not charged.

### Also on SandBase

Related: `mureka/song/describe`, `mureka/song/transcribe`.

---
Machine-readable: [`catalog/models/mureka/song/recognize.json`](../../../../catalog/models/mureka/song/recognize.json) · Store page: https://www.sandbase.ai/model/mureka/song/recognize
