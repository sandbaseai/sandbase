# ScrapeCreators Youtube Search API: pricing, parameters and code examples

`scrapecreators/youtube-search` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-search", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-search', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-search", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-search", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Type of content to search for. Plural forms: videos \| shorts \| channels \| playlists (not video/channel).  |
| `query` | string | yes | Search query. For stricter title matching, use YouTube's intitle: operator, for example intitle:"Foursquare Swarm". Quoted queries by themselves may still be broadened by YouTube when no fresh exact matches are…  |
| `region` | string |  | 2 letter country code of the country to put the proxy in.  |
| `sortBy` | string |  | Only relevance\|popular work. view_count, upload_date, and rating are NOT accepted (HTTP 400).  |
| `duration` | string |  | Duration of the video. Only applies to videos (not shorts). One of: under_3_min \| between_3_and_20_min \| over_20_min.  |
| `uploadDate` | string |  | Filter by upload date. One of: today \| this_week \| this_month \| this_year.  |
| `includeExtras` | string |  | This will get you the like + comment count and the description. To get the full details of the video, use the /v1/youtube/video endpoint. *This will slow down the response slightly.*.  |
| `continuationToken` | string |  | Continuation token to get more videos. Get 'continuationToken' from previous response.  |

## Details

This API queries YouTube by keyword and returns matching videos, channels, playlists, shorts, shelves, and live streams. It requires a search query string and accepts optional parameters to filter by upload date, video duration, content type, and geographic region.

### Use cases

- Track YouTube search rankings and visibility for specific brand or product keywords.
- Find recent video uploads and active live streams within specific time windows.
- Collect video identifiers related to a topic to query for deeper metrics.
- Surface topical YouTube Shorts and playlists matching niche search terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query. For stricter title matching, use YouTube's intitle: operator, for example intitle:"Foursquare Swarm". Quoted queries by themselves may still be broadened by YouTube when no fresh exact matches are available. |
| `uploadDate` | string | No | Filter by upload date. One of: today / this_week / this_month / this_year. |
| `sortBy` | string | No | Only relevance/popular work. view_count, upload_date, and rating are NOT accepted (HTTP 400). |
| `type` | string | No | Type of content to search for. Plural forms: videos / shorts / channels / playlists (not video/channel). |
| `duration` | string | No | Duration of the video. Only applies to videos (not shorts). One of: under_3_min / between_3_and_20_min / over_20_min. |
| `region` | string | No | 2 letter country code of the country to put the proxy in. |
| `continuationToken` | string | No | Continuation token to get more videos. Get 'continuationToken' from previous response. |
| `includeExtras` | string | No | This will get you the like + comment count and the description. To get the full details of the video, use the /v1/youtube/video endpoint. *This will slow down the response slightly.*. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "channels": [],
  "continuationToken": "EqICEgZjb2ZmZWUalAJTQlNDQVF0VldVTlhWbUphVmpOU2E0SUJDMXB0TmpGMk9WTjBRbWhyZ2dFTFRWbFFWbEZqWTBob1FWR0NBUXRwVDA1VVIzWjVYMjgzVVlJQkN6UmtMWEI0TjNWclZXUnZnZ0VMUXpaR...",
  "lives": [
    {
      "badges": [],
      "channel": {
        "handle": "channel/UCyUTC3jCAaLd639lo9n9Bqw",
        "id": "UCyUTC3jCAaLd639lo9n9Bqw",
        "thumbnail": "https://yt3.ggpht.com/b6hC-MMhYKEZRzTtnSQ-DE8IkXj-faspPmlTX6OVWHFErr-UxuadV1xer2nKwImms0WQ17s3Rw=s88-c-k-c0x00ffffff-no-rj",
        "title": "Cafe Cozy Jazz"
      },
      "id": "ITAiiJj69vM",
      "lengthSeconds": 42899,
      "lengthText": "11:54:59",
      "publishedTime": "2024-12-13T21:23:48.649Z",
      "publishedTimeText": "Streamed 2 years ago",
      "thumbnail": "https://i.ytimg.com/vi/ITAiiJj69vM/hq720.jpg?sqp=-oaymwEnCNAFEJQDSFryq4qpAxkIARUAAIhCGAHYAQHiAQoIGBACGAY4AUAB&rs=AOn4CLCfronotnTW9XHnQjEFvl4TyOgAAQ",
      "title": "Morning Living Coffee Jazz - Positive Jazz Playlist & Instrumental Bossa Nova for Begin the day,work",
      "type": "live",
      "url": "https://www.youtube.com/watch?v=ITAiiJj69vM",
      "viewCountInt": 1754952,
      "viewCountText": "1,754,952 views"
    }
  ],
  "playlists": [
    {
      "channel": {
        "channelUrl": "https://www.youtube.com/@undefined",
        "title": "Good Kid and more"
      },
      "id": "RDZm61v9StBhk",
      "playlistUrl": "https://www.youtube.com/playlist?list=RDZm61v9StBhk",
      "thumbnail": "https://i.ytimg.com/vi/Zm61v9StBhk/hqdefault.jpg?sqp=-oaymwEXCOADEI4CSFryq4qpAwkIARUAAIhCGAE=&rs=AOn4CLCTOUxrS3YUN7yNPfLbadCFsVb1KA",
      "title": "Mix - Good Kid - Coffee (Official Video)",
      "type": "playlist",
      "videoCount": null,
      "videoId": "Zm61v9StBhk",
      "videoUrl": "https://www.youtube.com/watch?v=Zm61v9StBhk"
    }
  ],
  "shelves": [],
  "shorts": [
    {
      "id": "wEzHu8oZcCM",
      "title": "Make my coffee with me!!",
      "type": "short",
      "url": "https://www.youtube.com/watch?v=wEzHu8oZcCM",
      "viewCountInt": null
    }
  ],
  "success": true,
  "videos": [
    {
      "badges": [
        "New"
      ],
      "channel": {
        "handle": "RelaxJazzCafe1990",
        "id": "UCZR3-lM6Z-n5_UGHlwx_Rpw",
        "thumbnail": "https://yt3.ggpht.com/ch7-gru5HaQqKEkGHQwCP4hmVmjD08v6u6Zl-S5lBJiZKskbpbwBIb1jTgm4xJWS4gxt5NMieA=s68-c-k-c0x00ffffff-no-rj",
        "title": "Relax Jazz Cafe"
      },
      "id": "UYCWVbZV3Rk",
      "lengthSeconds": 13307,
      "lengthText": "3:41:47",
      "publishedTime": "2026-12-13T10:23:48.649Z",
      "publishedTimeText": "11 hours ago",
      "thumbnail": "https://i.ytimg.com/vi/UYCWVbZV3Rk/hq720.jpg?sqp=-oaymwEnCNAFEJQDSFryq4qpAxkIARUAAIhCGAHYAQHiAQoIGBACGAY4AUAB&rs=AOn4CLA1smADvdPTH2u2EhPRR7SOf9oOwQ",
      "title": "Cozy Winter Coffee Shop Ambience ⛄ Warm Night with Smooth Jazz Instrumental Music for Relaxing, Work",
      "type": "video",
      "url": "https://www.youtube.com/watch?v=UYCWVbZV3Rk",
      "viewCountInt": 9969,
      "viewCountText": "9,969 views"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `continuationToken` | Pagination string that must be passed into subsequent requests to fetch the next page of search results. |
| `videos[].id` | Unique YouTube identifier string for the returned video. |
| `videos[].title` | Display title of the video. |
| `videos[].lengthSeconds` | Video runtime measured as an integer count of seconds. |
| `videos[].viewCountInt` | Total lifetime views for the video represented as an integer. |
| `videos[].channel.id` | Unique identifier of the channel that published the video. |
| `lives[].id` | Unique YouTube identifier string for the live broadcast or stream recording. |
| `playlists[].id` | Unique identifier string for the playlist. |
| `shorts[].id` | Unique YouTube identifier string for the short-form video. |

### Notes

- Paginate through results by extracting the `continuationToken` from the response and providing it in the `continuationToken` query parameter of the next request.
- The `sortBy` parameter only supports `relevance` and `popular`; passing `view_count`, `upload_date`, or `rating` results in an HTTP 400 error.
- The `type` filter requires plural strings: `videos`, `shorts`, `channels`, or `playlists`.
- To fetch complete engagement statistics, descriptions, or comment data for a video, pass the video ID to [youtube-video](/apis/scrapecreators/youtube-video).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-search.json`](../../../catalog/models/scrapecreators/youtube-search.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-search
