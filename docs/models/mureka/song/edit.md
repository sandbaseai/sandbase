# Mureka Song Edit API: pricing, parameters and code examples

`mureka/song/edit` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 per run, depending on parameters · **Modes:** async

Mureka Song Edit rewrites a selected time region of a Mureka song or uploaded audio with replacement lyrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.1 |

Formula: `0.1`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/edit", "edit_end": 48440, "edit_start": 35800, "lyrics": "Dance along with me, under golden skies\nDance along with me, we will touch the sky", "song_id": "174557994680323"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/edit', {'edit_end': 48440, 'edit_start': 35800, 'lyrics': 'Dance along with me, under golden skies\nDance along with me, we will touch the sky', 'song_id': '174557994680323'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/song/edit", {
  "edit_end": 48440,
  "edit_start": 35800,
  "lyrics": "Dance along with me, under golden skies\nDance along with me, we will touch the sky",
  "song_id": "174557994680323"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/song/edit", sandbase.Params{
	"edit_end": 48440,
	"edit_start": 35800,
	"lyrics": "Dance along with me, under golden skies\nDance along with me, we will touch the sky",
	"song_id": "174557994680323",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lyrics` | string | yes | Replacement lyrics for the selected region, up to 3,000 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id` or `upload_audio_id`.  |
| `edit_end` | integer | yes | End of the region to rewrite, in milliseconds. The region must be at least 3 seconds (3000 ms) long. range 0– |
| `edit_start` | integer | yes | Start of the region to rewrite, in milliseconds. range 0– |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id` or `upload_audio_id`.  |

## Details

Mureka Song Edit replaces the vocals in one region (at least 3 seconds) of a Mureka song or uploaded audio with new lyrics.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One of `song_id` / `upload_audio_id`. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One of `song_id` / `upload_audio_id`. |
| `lyrics` | string, required, up to 3,000 chars | — | New lyrics for the region. |
| `edit_start` | integer (ms), required | — | Region start in milliseconds. |
| `edit_end` | integer (ms), required | — | Region end in milliseconds; region ≥ 3 s. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.10 per edited region. Each request returns one song.

| Request | Price |
|---|---|
| One edit | $0.10 |
| 10 edits | $1.00 |

Failed runs are not charged.

### Prompting

- Match the replacement lyrics to the length of the region you rewrite.

### Also on SandBase

Related: `mureka/9.5/song`, `mureka/8/song/extend`.

---
Machine-readable: [`catalog/models/mureka/song/edit.json`](../../../../catalog/models/mureka/song/edit.json) · Store page: https://www.sandbase.ai/model/mureka/song/edit
