# Mureka Music Transcription API: pricing, parameters and code examples

`mureka/song/transcribe` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.2 per run, depending on parameters · **Modes:** async

Mureka Music Transcription converts a Mureka song or uploaded music into a ZIP archive that can include MusicXML, PDF sheet music and timestamped lyrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.2 |

Formula: `0.2`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/transcribe"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/transcribe', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/song/transcribe", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/song/transcribe", sandbase.Params{})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string |  | MP3, WAV or M4A file or URL, 10 seconds to 10 minutes and up to 100 MB. Provide exactly one of `song_id`, `upload_audio_id` or `audio`.  |
| `title` | string |  | Optional title used for the generated transcription files, up to 50 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id`, `upload_audio_id` or `audio`.  |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id`, `upload_audio_id` or `audio`.  |

## Details

Mureka Music Transcription turns a song into sheet music: a ZIP with MusicXML, PDF score and timed lyrics when available.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One source only. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One source only. |
| `audio` | audio file or URL | — | MP3/WAV/M4A, 10 s–10 min, ≤ 100 MB. One source only. |
| `title` | string, up to 50 chars | — | Title for the output files. |

### Output

- `url`: ZIP archive with MusicXML, PDF sheet music and timestamped lyrics when available.

### Billing

$0.20 per transcribed song.

| Request | Price |
|---|---|
| One song | $0.20 |
| 5 songs | $1.00 |

Failed runs are not charged.

### Also on SandBase

Related: `mureka/song/describe`, `mureka/song/recognize`.

---
Machine-readable: [`catalog/models/mureka/song/transcribe.json`](../../../../catalog/models/mureka/song/transcribe.json) · Store page: https://www.sandbase.ai/model/mureka/song/transcribe
