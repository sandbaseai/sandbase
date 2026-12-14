# ScrapeCreators Youtube Video Comments API: pricing, parameters and code examples

`scrapecreators/youtube-video-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count, reply count, and post date.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-video-comments", "url": "<url>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-video-comments', {'url': '<url>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-video-comments", {
  "url": "<url>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-video-comments", sandbase.Params{
	"url": "<url>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-video-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | YouTube video URL.  |
| `order` | string |  | Order of comments.  |
| `continuationToken` | string |  | Continuation token to get more comments. Get 'continuationToken' from previous response.  |

## Details

A list under comments, one row per item. The response also carries success, continuationToken. Pass back as continuationToken for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count, reply count, and post date. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-video-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "<url>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | YouTube video URL. |
| `order` | string | No | Order of comments. |
| `continuationToken` | string | No | Continuation token to get more comments. Get 'continuationToken' from previous response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "id": "<id>",
      "content": "<content>",
      "publishedTimeText": "<publishedTimeText>",
      "publishedTime": "<publishedTime>",
      "replyLevel": 0,
      "author": {},
      "engagement": {},
      "repliesContinuationToken": "<repliesContinuationToken>"
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-video-comments.json`](../../../catalog/models/scrapecreators/youtube-video-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-video-comments
