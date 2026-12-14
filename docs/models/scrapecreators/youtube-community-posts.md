# ScrapeCreators Youtube Community Posts API: pricing, parameters and code examples

`scrapecreators/youtube-community-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video, like count, post time, channel info, and a continuationToken when YouTube has more results.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-community-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-community-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-community-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-community-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-community-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string |  | YouTube channel handle.  |
| `channelId` | string |  | YouTube channel ID.  |
| `continuationToken` | string |  | Continuation token to get more community posts. Get 'continuationToken' from previous response.  |

## Details

A list under posts, one row per item. The response also carries success, continuationToken. Pass back as continuationToken for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video, like count, post time, channel info, and a continuationToken when YouTube has more results. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-community-posts" \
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
| `continuationToken` | string | No | Continuation token to get more community posts. Get 'continuationToken' from previous response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "id": "<id>",
      "url": "<url>",
      "channel": {},
      "content": "<content>",
      "image": "<image>",
      "images": [],
      "likeCountText": "<likeCountText>",
      "likeCount": 0,
      "publishedTimeText": "<publishedTimeText>",
      "publishedTime": "<publishedTime>",
      "video": {}
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-community-posts.json`](../../../catalog/models/scrapecreators/youtube-community-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-community-posts
