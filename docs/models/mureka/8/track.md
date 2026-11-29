# Mureka 8 Track API: pricing, parameters and code examples

`mureka/8/track` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.09 per run, depending on parameters · **Modes:** async

Mureka 8 Track generates a new vocal or instrument track, such as drums, bass or strings, for an existing Mureka song or uploaded audio.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.09 |

Formula: `0.09`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/8/track", "generate_type": "Bass", "prompt": "Punchy funk bass line locked to the kick drum", "song_id": "174557994680323"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/8/track', {'generate_type': 'Bass', 'prompt': 'Punchy funk bass line locked to the kick drum', 'song_id': '174557994680323'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/8/track", {
  "generate_type": "Bass",
  "prompt": "Punchy funk bass line locked to the kick drum",
  "song_id": "174557994680323"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/8/track", sandbase.Params{
	"generate_type": "Bass",
	"prompt": "Punchy funk bass line locked to the kick drum",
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
| `lyrics` | string |  | Lyrics for a generated vocal track, up to 5,000 characters. Use with `generate_type` `Vocals`.  |
| `prompt` | string | yes | Musical style and performance of the new track, up to 1,024 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id` or `upload_audio_id`.  |
| `generate_end` | integer |  | Optional end of the generation region, in milliseconds. Requires `generate_start` and must be greater than it. range 0– |
| `vocal_gender` | string |  | Preferred vocal gender; only valid when `generate_type` is `Vocals`. one of: `female`, `male` |
| `generate_type` | string | yes | Type of track to generate. one of: `Vocals`, `Instrumental`, `Drums`, `Bass`, `Guitar`, `Keyboard`, `Percussion`, `Strings`, `Synth`, `FX`, `Brass`, `Woodwinds` |
| `generate_start` | integer |  | Optional start of the generation region, in milliseconds. range 0– |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id` or `upload_audio_id`.  |

## Details

Mureka 8 Track adds one new part (vocals, drums, bass, guitar, strings and more) to an existing song, optionally only in a time region.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One of `song_id` / `upload_audio_id`. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One of `song_id` / `upload_audio_id`. |
| `generate_type` | `Vocals` / `Instrumental` / `Drums` / `Bass` / `Guitar` / `Keyboard` / `Percussion` / `Strings` / `Synth` / `FX` / `Brass` / `Woodwinds`, required | — | Track to add. |
| `prompt` | string, required, up to 1,024 chars | — | Style of the new track. |
| `lyrics` | string, up to 5,000 chars | — | For `Vocals` tracks. |
| `vocal_gender` | `female` / `male` | — | Only with `generate_type` `Vocals`. |
| `generate_start` | integer (ms) | — | Region start in milliseconds. |
| `generate_end` | integer (ms) | — | Region end in ms; needs `generate_start`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.09 per track. Each request returns one result.

| Request | Price |
|---|---|
| One track | $0.09 |
| 10 tracks | $0.90 |

Failed runs are not charged.

### Prompting

- Describe how the new part should play (rhythm, tone, energy) in `prompt`.

### Also on SandBase

Related: `mureka/song/stem`.

---
Machine-readable: [`catalog/models/mureka/8/track.json`](../../../../catalog/models/mureka/8/track.json) · Store page: https://www.sandbase.ai/model/mureka/8/track
