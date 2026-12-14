# ScrapeCreators Reddit Search Posts API: pricing, parameters and code examples

`scrapecreators/reddit-search-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Searches across all of Reddit for posts or comments matching a query.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/reddit-search-posts", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/reddit-search-posts', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/reddit-search-posts", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/reddit-search-posts", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/reddit-search-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Prefer relevance when you want posts matching the query. One of: relevance \| new \| top \| comment_count. sort=new is chronological newest-first and often returns weakly related or unrelated sitewide posts (not "recent…  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `after` | string |  | Pagination token from the previous response (after) to get the next page.  |
| `query` | string | yes | Search query.  |
| `filter` | string |  | Search posts or comments. Default posts.  |
| `timeframe` | string |  | Post search timeframe. One of: all \| day \| week \| month \| year.  |

## Details

A list under posts, one row per item. The response also carries success, after. Pass back as after for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Searches across all of Reddit for posts or comments matching a query. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/reddit-search-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query. |
| `sort` | string | No | Prefer relevance when you want posts matching the query. One of: relevance / new / top / comment_count. sort=new is chronological newest-first and often returns weakly related or unrelated sitewide posts (not "recent posts about X"). Brand/token queries may also match colloquial substrings under new. Comment search supports relevance, new, and top; comment_count is for post search only. |
| `filter` | string | No | Search posts or comments. Default posts. |
| `timeframe` | string | No | Post search timeframe. One of: all / day / week / month / year. |
| `after` | string | No | Pagination token from the previous response (after) to get the next page. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "id": "<id>",
      "author": "<author>",
      "author_fullname": "<author_fullname>",
      "subreddit": "<subreddit>",
      "title": "<title>",
      "downs": 0,
      "name": "<name>",
      "upvote_ratio": 0,
      "ups": 0,
      "total_awards_received": 0,
      "score": 0,
      "created": 0,
      "num_comments": 0,
      "url": "<url>",
      "is_video": false,
      "created_utc": 0
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/reddit-search-posts.json`](../../../catalog/models/scrapecreators/reddit-search-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/reddit-search-posts
