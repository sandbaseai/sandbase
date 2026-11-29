# Mureka Lyrics Video API: pricing, parameters and code examples

`mureka/lyrics-video` · video generation model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 per run, depending on parameters · **Modes:** async

Mureka Lyrics Video turns a Mureka song or uploaded audio into a lyrics video with selectable layout, aspect ratio, title, background and cover.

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
  -d '{"model": "mureka/lyrics-video", "lyrics_end_row": 3, "lyrics_start_row": 1, "song_id": "174557994680323", "title": "Sing Along"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/lyrics-video', {'lyrics_end_row': 3, 'lyrics_start_row': 1, 'song_id': '174557994680323', 'title': 'Sing Along'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/lyrics-video", {
  "lyrics_end_row": 3,
  "lyrics_start_row": 1,
  "song_id": "174557994680323",
  "title": "Sing Along"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/lyrics-video", sandbase.Params{
	"lyrics_end_row": 3,
	"lyrics_start_row": 1,
	"song_id": "174557994680323",
	"title": "Sing Along",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `title` | string |  | Optional title displayed in the lyrics video.  |
| `layout` | string |  | Visual layout template for the lyrics video. one of: `layout_1`, `layout_2`, `layout_3`, `layout_4`, `layout_5`, `layout_6`, `layout_7`; default `"layout_1"` |
| `song_id` | string |  | `song_id` returned by a Mureka song or instrumental model (`mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`, or an instrumental model). Provide exactly one of `song_id` or `upload_audio_id`.  |
| `cover_image` | string |  | Optional JPG, PNG or WebP cover image file or URL. Not supported with `layout_1`.  |
| `aspect_ratio` | string |  | Output video aspect ratio. one of: `16:9`, `9:16`, `3:4`, `4:3`; default `"9:16"` |
| `background_id` | string |  | Background image ID returned by `mureka/files/upload` with purpose `lyrics-video`.  |
| `selection_end` | integer |  | End of the audio range in milliseconds. Use together with `selection_start`; cannot be combined with `lyrics_start_row` / `lyrics_end_row`. range 0– |
| `lyrics_end_row` | integer |  | Last lyric row to include. Use together with `lyrics_start_row`; cannot be combined with `selection_start` / `selection_end`. range 1– |
| `selection_start` | integer |  | Start of the audio range in milliseconds. Use together with `selection_end`; cannot be combined with `lyrics_start_row` / `lyrics_end_row`. One complete pair (time range or lyric rows) is required. range 0– |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id` or `upload_audio_id`.  |
| `lyrics_start_row` | integer |  | First lyric row to include, starting at 1. Use together with `lyrics_end_row`; cannot be combined with `selection_start` / `selection_end`. range 1– |

## Details

Mureka Lyrics Video renders a lyrics video for a Mureka `song_id` or an uploaded audio ID, for a time range or a range of lyric rows.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From a Mureka song or instrumental model (`mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`, or an instrumental model). One of `song_id` / `upload_audio_id`. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One of `song_id` / `upload_audio_id`. |
| `selection_start` | integer (ms) | — | Range start in ms. Pair with `selection_end`; not with lyric rows. |
| `selection_end` | integer (ms) | — | Range end in ms. Pair with `selection_start`. |
| `lyrics_start_row` | integer ≥ 1 | — | First lyric row. Pair with `lyrics_end_row`; not with a time range. |
| `lyrics_end_row` | integer ≥ 1 | — | Last lyric row. Pair with `lyrics_start_row`. |
| `aspect_ratio` | `16:9` / `9:16` / `3:4` / `4:3` | `9:16` | Video aspect ratio. |
| `layout` | `layout_1` … `layout_7` | `layout_1` | Layout template; `layout_1` does not show a cover. |
| `title` | string | — | Title shown in the video. |
| `background_id` | string | — | From `mureka/files/upload` (purpose `lyrics-video`). |
| `cover_image` | image file or URL | — | JPG/PNG/WebP cover; not with `layout_1`. |

### Billing

$0.10 per lyrics video.

| Request | Price |
|---|---|
| One video | $0.10 |
| 10 videos | $1.00 |

Failed runs are not charged.

### Prompting

- Give one source (`song_id` or `upload_audio_id`) and one range: `selection_start` + `selection_end`, or `lyrics_start_row` + `lyrics_end_row`.

### Also on SandBase

Related: `mureka/9.5/song`, `mureka/files/upload`.

---
Machine-readable: [`catalog/models/mureka/lyrics-video.json`](../../../catalog/models/mureka/lyrics-video.json) · Store page: https://www.sandbase.ai/model/mureka/lyrics-video
