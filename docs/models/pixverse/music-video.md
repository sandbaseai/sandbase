# PixVerse Music Video API: pricing, parameters and code examples

`pixverse/music-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $21.6 per call · **Modes:** async

PixVerse Music Video (VibeMV) turns a 10 second to 6 minute song into a music video in one of 16 visual styles, with optional character and style reference images, lyric subtitles and lip sync.

## Pricing

- Depends on parameters (`params.audio`, `params.resolution`, `usage.duration`).

Formula: `Math.min(360.0, Math.max(10.0, Math.ceil(usage.duration ?? media_duration(params.audio) ?? 360.0))) * ((params.resolution ?? "720p") == "1080p" ? 0.09 : 0.06)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/music-video", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/music-video', {'audio': '<audio>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/music-video", {
  "audio": "<audio>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/music-video", sandbase.Params{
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
| `audio` | string | yes | MP3 or WAV song, 10 seconds to 6 minutes. The video matches its length.  |
| `image` | string |  | Optional character reference image.  |
| `style` | string |  | Visual style. `Custom` uses `style_image`. one of: `Custom`, `Cinematic`, `Lo-fi`, `Dreamscape`, `Woolen Felt`, `Candy`, `Golden Age`, `Voxel`, `Retro Game`, `Claymation`, `Woodland Tale`, `Impressionism` …; default `"Cinematic"` |
| `lyrics` | string |  | Optional lyrics shown as subtitles.  |
| `lip_sync` | boolean |  | Make characters mouth the vocals. Works best with a character image. default `false` |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`; default `"720p"` |
| `music_style` | string |  | Optional musical genre to guide the visuals, for example `synthwave`.  |
| `style_image` | string |  | Optional style reference image, used only with the `Custom` style.  |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`; default `"16:9"` |

## Details

PixVerse Music Video (VibeMV) turns a song of 10 seconds to 6 minutes into a music video of the same length, in one of 16 visual styles, with optional character and style references, lyric subtitles and lip sync.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio URL, required | — | MP3 or WAV, 10 seconds to 6 minutes. |
| `style` | 16 styles, e.g. `Cinematic` / `Lo-fi` / `Claymation` / `Custom` | `Cinematic` | `Custom` uses `style_image`. |
| `resolution` | `720p` / `1080p` | `720p` | Affects price. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` | `16:9` | |
| `image` | image URL | — | Character reference. |
| `style_image` | image URL | — | Style reference for `Custom`. |
| `lyrics` | string | — | Shown as subtitles. |
| `music_style` | string | — | Genre hint for the visuals. |
| `lip_sync` | boolean | `false` | Characters mouth the vocals; best with `image`. |
### Billing
Per second of audio, rounded up, with a 10-second minimum: $0.06/s at 720p, $0.09/s at 1080p.
| Audio | 720p | 1080p |
|---|---|---|
| 10 s | $0.60 | $0.90 |
| 1 min | $3.60 | $5.40 |
| 3 min | $10.80 | $16.20 |
Failed runs are not charged.
### Prompting
- Add `lyrics` and `music_style` to steer scenes toward the song.
- Turn on `lip_sync` with a character `image` for performance-style videos.
### Also on SandBase
Related: `pixverse/lipsync`, `pixverse/v6`.

---
Machine-readable: [`catalog/models/pixverse/music-video.json`](../../../catalog/models/pixverse/music-video.json) · Store page: https://www.sandbase.ai/model/pixverse/music-video
