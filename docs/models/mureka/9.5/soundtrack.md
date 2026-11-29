# Mureka 9.5 Soundtrack API: pricing, parameters and code examples

`mureka/9.5/soundtrack` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 per run, depending on parameters · **Modes:** async

Mureka 9.5 Soundtrack composes a soundtrack that fits an uploaded video or image, with optional style guidance and audio range control.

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
  -d '{"model": "mureka/9.5/soundtrack", "prompt": "Uplifting cinematic strings that build to a hopeful finale", "video_id": "174588346761217"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/9.5/soundtrack', {'prompt': 'Uplifting cinematic strings that build to a hopeful finale', 'video_id': '174588346761217'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/9.5/soundtrack", {
  "prompt": "Uplifting cinematic strings that build to a hopeful finale",
  "video_id": "174588346761217"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/9.5/soundtrack", sandbase.Params{
	"prompt": "Uplifting cinematic strings that build to a hopeful finale",
	"video_id": "174588346761217",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string |  | Optional description of the soundtrack style and mood.  |
| `image_id` | string |  | Image ID returned by `mureka/files/upload` with purpose `soundtrack` (images up to 50 MB). Provide exactly one of `video_id` or `image_id`.  |
| `video_id` | string |  | Video ID returned by `mureka/files/upload` with purpose `soundtrack` (videos up to 100 MB). Provide exactly one of `video_id` or `image_id`.  |
| `audio_end` | integer |  | End time of the soundtrack audio in milliseconds. Used together with `audio_start`; if it exceeds the song length, generation stops at the end of the song. The segment must be at least 3 seconds; a 1-second fade-out is…  |
| `audio_start` | integer |  | Start time of the soundtrack audio in milliseconds. If only `audio_start` is set, generation starts there and runs for the video duration. The segment must be at least 3 seconds; a 1-second fade-in is added.  |

## Details

Mureka 9.5 Soundtrack scores a video or image uploaded through `mureka/files/upload` (purpose `soundtrack`), with an optional style prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video_id` | string | — | From `mureka/files/upload` (purpose `soundtrack`). One of `video_id` / `image_id`. |
| `image_id` | string | — | From `mureka/files/upload` (purpose `soundtrack`). One of `video_id` / `image_id`. |
| `prompt` | string, up to 1,024 chars | — | Optional style and mood. |
| `audio_start` | integer (ms) | — | Start of the audio segment in milliseconds. |
| `audio_end` | integer (ms) | — | End of the audio segment in milliseconds (with `audio_start`). |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.1 per soundtrack. Each request returns one result.

| Request | Price |
|---|---|
| One soundtrack | $0.10 |
| 10 soundtracks | $1.00 |

Failed runs are not charged.

### Prompting

- Upload the video or image first with `mureka/files/upload` (purpose `soundtrack`), then pass `video_id` or `image_id`.

### Also on SandBase

Related: `mureka/9/soundtrack`, `mureka/8/soundtrack`, `mureka/files/upload`.

---
Machine-readable: [`catalog/models/mureka/9.5/soundtrack.json`](../../../../catalog/models/mureka/9.5/soundtrack.json) · Store page: https://www.sandbase.ai/model/mureka/9.5/soundtrack
