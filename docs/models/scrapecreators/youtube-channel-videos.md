# ScrapeCreators Youtube Channel Videos API: pricing, parameters and code examples

`scrapecreators/youtube-channel-videos` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view count (views), post date, duration, and description.

## Pricing

- **$0.002 per call** (USD)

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

A list under videos, one row per item. The response also carries success, continuationToken. Pass back as continuationToken for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view count (views), post date, duration, and description. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "videos": [
    {
      "type": "<type>",
      "id": "<id>",
      "url": "<url>",
      "title": "<title>",
      "description": "<description>",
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
Machine-readable: [`catalog/models/scrapecreators/youtube-channel-videos.json`](../../../catalog/models/scrapecreators/youtube-channel-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-channel-videos
