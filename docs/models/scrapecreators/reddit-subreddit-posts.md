# ScrapeCreators Reddit Subreddit Posts API: pricing, parameters and code examples

`scrapecreators/reddit-subreddit-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches posts from a subreddit with sorting and filtering options.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/reddit-subreddit-posts", "subreddit": "<subreddit>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/reddit-subreddit-posts', {'subreddit': '<subreddit>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/reddit-subreddit-posts", {
  "subreddit": "<subreddit>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/reddit-subreddit-posts", sandbase.Params{
	"subreddit": "<subreddit>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/reddit-subreddit-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `after` | string |  | After to get more posts. Get 'after' from previous response.  |
| `subreddit` | string | yes | Subreddit name (with or without r/ prefix or Reddit URL).  |
| `timeframe` | string |  | Timeframe to get posts from.  |

## Details

A list under posts, one row per item. The response also carries success, after. Pass back as after for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches posts from a subreddit with sorting and filtering options. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/reddit-subreddit-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"subreddit": "<subreddit>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `subreddit` | string | Yes | Subreddit name (with or without r/ prefix or Reddit URL). |
| `sort` | string | No | Sort order. |
| `timeframe` | string | No | Timeframe to get posts from. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |
| `after` | string | No | After to get more posts. Get 'after' from previous response. |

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
      "link_flair_text": "<link_flair_text>",
      "selftext": "<selftext>",
      "selftext_html": "<selftext_html>",
      "downs": 0,
      "name": "<name>",
      "upvote_ratio": 0,
      "ups": 0,
      "total_awards_received": 0,
      "score": 0,
      "created": 0,
      "num_comments": 0,
      "url": "<url>",
      "subreddit_subscribers": 0,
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
Machine-readable: [`catalog/models/scrapecreators/reddit-subreddit-posts.json`](../../../catalog/models/scrapecreators/reddit-subreddit-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/reddit-subreddit-posts
