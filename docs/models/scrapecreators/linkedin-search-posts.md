# ScrapeCreators Linkedin Search Posts API: pricing, parameters and code examples

`scrapecreators/linkedin-search-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post details such as description, author, media, images, like count, comment count, and published date when…

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/linkedin-search-posts", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/linkedin-search-posts', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/linkedin-search-posts", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/linkedin-search-posts", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/linkedin-search-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Keyword or phrase to search for in public LinkedIn posts.  |
| `cursor` | string |  | The cursor returned from the previous response. The maximum cursor is 11; cursor 12 or greater returns a 400 response.  |
| `date_posted` | string |  | Google-indexed date window. One of: last-hour \| last-day \| last-week \| last-month \| last-year. Values like past-week / past-day are NOT accepted (provider rejects them).  |

## Details

A list under posts, one row per item. The response also carries success, query, cursor. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post details such as description, author, media, images, like count, comment count, and published date when LinkedIn exposes them. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/linkedin-search-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword or phrase to search for in public LinkedIn posts. |
| `date_posted` | string | No | Google-indexed date window. One of: last-hour / last-day / last-week / last-month / last-year. Values like past-week / past-day are NOT accepted (provider rejects them). |
| `cursor` | string | No | The cursor returned from the previous response. The maximum cursor is 11; cursor 12 or greater returns a 400 response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "url": "<url>",
      "datePublished": "<datePublished>",
      "description": "<description>",
      "media": "<media>",
      "images": [],
      "image": "<image>",
      "author": {},
      "comments": [],
      "likeCount": 0,
      "commentCount": 0
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/linkedin-search-posts.json`](../../../catalog/models/scrapecreators/linkedin-search-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/linkedin-search-posts
