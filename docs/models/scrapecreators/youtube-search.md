# ScrapeCreators Youtube Search API: pricing, parameters and code examples

`scrapecreators/youtube-search` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams.

## Pricing

- **$0.002 per call** (USD)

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

A list under videos, one row per item. The response also carries success, channels, playlists, shorts, shelves, lives, continuationToken. Pass back as continuationToken for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "videos": [
    {
      "type": "<type>",
      "id": "<id>",
      "url": "<url>",
      "title": "<title>",
      "thumbnail": "<thumbnail>",
      "channel": {},
      "viewCountText": "<viewCountText>",
      "viewCountInt": 0,
      "publishedTimeText": "<publishedTimeText>",
      "publishedTime": "<publishedTime>",
      "lengthText": "<lengthText>",
      "lengthSeconds": 0,
      "badges": []
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-search.json`](../../../catalog/models/scrapecreators/youtube-search.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-search
