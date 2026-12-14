# ScrapeCreators Youtube Channel Videos API: pricing, parameters and code examples

`scrapecreators/youtube-channel-videos` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view count (views), post date, duration, and description.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-channel-videos"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-channel-videos', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-channel-videos", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-channel-videos", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-channel-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort by latest or popular.  |
| `handle` | string |  | YouTube channel handle.  |
| `channelId` | string |  | YouTube channel ID.  |
| `includeExtras` | string |  | This will get you the like + comment count and the description. To get the full details of the video, use the /v1/youtube/video endpoint. Honestly, if you use this param, the error rate is higher. We might deprecate…  |
| `continuationToken` | string |  | Continuation token to get more videos. Get 'continuationToken' from previous response.  |

## Details

Returns a paginated list of public videos uploaded by a specified YouTube channel. It requires either a channel handle or channel ID, and accepts parameters for sorting and pagination tokens. Each video entry includes core metadata such as title, URL, view count, upload timestamps, and duration.

### Use cases

- Tracking new video uploads from specific YouTube creators over time.
- Auditing a channel's catalog to identify top-performing videos by view count.
- Extracting video durations and descriptions for media archiving and indexing.
- Fetching sequential pages of channel videos using pagination tokens for bulk catalog analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-channel-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `channelId` | string | No | YouTube channel ID. |
| `handle` | string | No | YouTube channel handle. |
| `sort` | string | No | Sort by latest or popular. |
| `continuationToken` | string | No | Continuation token to get more videos. Get 'continuationToken' from previous response. |
| `includeExtras` | string | No | This will get you the like + comment count and the description. To get the full details of the video, use the /v1/youtube/video endpoint. Honestly, if you use this param, the error rate is higher. We might deprecate this param in the future. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "channels": [],
  "continuationToken": "4qmFsgKzCxIYVUNMQV9EaVIxRmZLTnZqdVVwQkhteWxRGpYLOGdhcUNCcW5DSHFrQ0RxaENBb2tObVZoTnpVME5ETXRNREF3TUMweU9ETXlMVGd3TkRNdFpEUm1OVFEzWmprd056UTBFdmdIUVZkV05XUldTM...",
  "lives": [],
  "playlists": [],
  "shelves": [],
  "shorts": [],
  "success": true,
  "videos": [
    {
      "badges": [],
      "channel": {
        "handle": "NASA",
        "id": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "thumbnail": "https://yt3.googleusercontent.com/eIf5fNPcIcj9ig-wZBeq4stFy1lgjWTW1nLT5dYlFkHZprZ03QBiMcbpwNMB6XSBjrSFGtAGQg=s160-c-k-c0x00ffffff-no-rj",
        "title": "NASA"
      },
      "commentCountInt": null,
      "description": "What mysteries lie within Jupiter's moon, Europa?\n\nOur Europa Clipper spacecraft is on its way to find out. Europa Clipper lifted off from Earth in 2024 and ...",
      "durationFormatted": "01:02:47",
      "durationMs": 3767000,
      "genre": "Science & Technology",
      "id": "Lbnb_HZP9io",
      "lengthSeconds": 3767,
      "lengthText": "1:02:47",
      "likeCountInt": 21549,
      "likeCountText": "21549",
      "publishDate": "2026-12-03T12:59:53-08:00",
      "publishedTime": "2026-12-03T21:23:47.225Z",
      "publishedTimeText": "10 days ago",
      "thumbnail": "https://i.ytimg.com/vi/Lbnb_HZP9io/hq720.jpg?sqp=-oaymwEnCNAFEJQDSFryq4qpAxkIARUAAIhCGAHYAQHiAQoIGBACGAY4AUAB&rs=AOn4CLBqlfaWb-OAvPkOiaobGhQsa4MMiQ",
      "title": "The Europa Concept (Full Documentary)",
      "type": "video",
      "url": "https://www.youtube.com/watch?v=Lbnb_HZP9io",
      "viewCountInt": 1512218,
      "viewCountText": "1,512,218"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `success` | Boolean flag indicating whether the API request executed successfully. |
| `continuationToken` | Pagination token used in subsequent requests to retrieve the next page of videos. |
| `videos[].id` | Unique YouTube video identifier string. |
| `videos[].title` | Title of the uploaded video. |
| `videos[].url` | Full web URL to watch the video on YouTube. |
| `videos[].viewCountInt` | Total number of views the video has received as an integer. |
| `videos[].lengthSeconds` | Total length of the video in seconds. |
| `videos[].publishDate` | Upload timestamp formatted as an ISO 8601 string with timezone offset. |
| `videos[].channel.handle` | Handle of the YouTube channel that uploaded the video. |
| `videos[].thumbnail` | Direct URL to the primary preview image thumbnail for the video. |

### Notes

- Specify the target channel using either `channelId` or `handle` (for example, 'nasa').
- Paginate through results by taking the `continuationToken` from the response and passing it in the next request's `continuationToken` parameter.
- Results can be ordered using the `sort` parameter, which accepts 'latest' or 'popular'.
- To retrieve complete metadata, transcripts, or comment threads for an individual video, query [scrapecreators/youtube-video](/apis/scrapecreators/youtube-video) or [scrapecreators/youtube-video-comments](/apis/scrapecreators/youtube-video-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-channel-videos.json`](../../../catalog/models/scrapecreators/youtube-channel-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-channel-videos
