# ScrapeCreators Bluesky User Posts API: pricing, parameters and code examples

`scrapecreators/bluesky-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed content, replyCount, repostCount, likeCount, quoteCount, and indexedAt.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/bluesky-user-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/bluesky-user-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/bluesky-user-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/bluesky-user-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/bluesky-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string |  | Bluesky handle.  |
| `user_id` | string |  | Bluesky 'did'. (For some reason Bluesky calls their user ids, 'did' for whatever reason).  |

## Details

A list under feed, one row per item. The response also carries success, cursor. Returned by the vendor. This route takes no cursor option, so only the first page is reachable. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed content, replyCount, repostCount, likeCount, quoteCount, and indexedAt. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/bluesky-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | No | Bluesky handle. |
| `user_id` | string | No | Bluesky 'did'. (For some reason Bluesky calls their user ids, 'did' for whatever reason). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "feed": [
    {
      "uri": "<uri>",
      "cid": "<cid>",
      "author": {},
      "record": {},
      "embed": {},
      "replyCount": 0,
      "repostCount": 0,
      "likeCount": 0,
      "quoteCount": 0,
      "indexedAt": "<indexedAt>",
      "labels": []
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/bluesky-user-posts.json`](../../../catalog/models/scrapecreators/bluesky-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/bluesky-user-posts
