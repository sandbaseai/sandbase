# YouTube Video Captions API (youtube/video-captions): pricing, parameters and code examples

`youtube/video-captions` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fvideo-captions#inspect)

**Price:** $0.014286 per call · **Modes:** sync

Get available caption tracks for a YouTube video or request captions in SRT, XML, JSON3, or plain-text format. Use it to support transcription, accessibility, localization, or text analysis.

## Pricing

- **$0.014286 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fvideo-captions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fvideo-captions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/video-captions", "videoId": "dQw4w9WgXcQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/video-captions', {'videoId': 'dQw4w9WgXcQ'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/video-captions", {
  "videoId": "dQw4w9WgXcQ"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "youtube/video-captions", sandbase.Params{
		"videoId": "dQw4w9WgXcQ",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/video-captions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `format` | string |  | Caption output format. one of: `srt`, `xml`, `json3`, `txt`; default `"srt"` |
| `videoId` | string | yes | The unique identifier for a YouTube video.  |
| `languageCode` | string |  | Caption language code, such as en, zh-Hans, or a.en. Leave it empty to retrieve available caption tracks.  |

## Details

This API returns the caption tracks available for a YouTube video. It needs a `videoId`. If you also pass `languageCode`, it returns the captions for that language in the format you set with `format`.

### Use cases

- List which caption languages a video offers before you decide what to download.
- Check whether a video has English captions before you queue it for transcription.
- Build a language picker for a video player or localization tool from the track list.
- Collect caption text in `srt`, `xml`, `json3`, or `txt` format for text analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/video-captions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"videoId": "dQw4w9WgXcQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `videoId` | string | Yes | The unique identifier for a YouTube video. |
| `format` | string | No | Caption output format. |
| `languageCode` | string | No | Caption language code, such as en, zh-Hans, or a.en. Leave it empty to retrieve available caption tracks. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "captions": [
    {
      "language_code": "en",
      "language_name": "English"
    }
  ],
  "video_id": "dQw4w9WgXcQ"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `video_id` | The ID of the video the caption tracks belong to. It matches the `videoId` you sent. |
| `captions[]` | One entry for each caption track available for the video. |
| `captions[].language_code` | The code for the track language, such as `en`, `de`, or `ja`. Pass this value as `languageCode` to request the captions for that track. |
| `captions[].language_name` | The language name for the track in English, such as `English` or `German`. |

### Notes

- Send only `videoId` to get the list of tracks. Add `languageCode` to request the caption content.
- `format` accepts `srt`, `xml`, `json3`, or `txt`. The default is `srt`.
- Get the `videoId` from a video URL, or from [YouTube Search](search.md) or [YouTube Channel Videos](channel-videos.md).
- For a transcript endpoint, see [YouTube Video Transcript](video-transcript.md).

### Pricing

$0.014286 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/video-captions.json`](../../../catalog/models/youtube/video-captions.json) · Store page: https://www.sandbase.ai/model/youtube/video-captions
