# ScrapeCreators Facebook Profile Posts API: pricing, parameters and code examples

`scrapecreators/facebook-profile-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Returns publicly visible Facebook profile posts, limited to 3 posts per page due to API limitations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-profile-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-profile-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-profile-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-profile-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-profile-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Facebook profile URL.  |
| `cursor` | string |  | To paginate through the posts.  |
| `pageId` | string |  | Facebook profile page id.  |

## Details

A list under posts, one row per item. The response also carries success, cursor. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Returns publicly visible Facebook profile posts, limited to 3 posts per page due to API limitations. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-profile-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | Facebook profile URL. |
| `pageId` | string | No | Facebook profile page id. |
| `cursor` | string | No | To paginate through the posts. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "id": "<id>",
      "text": "<text>",
      "url": "<url>",
      "permalink": "<permalink>",
      "author": {},
      "videoDetails": {},
      "reactionCount": 0,
      "commentCount": 0,
      "publishTime": 0,
      "topComments": []
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-profile-posts.json`](../../../catalog/models/scrapecreators/facebook-profile-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-profile-posts
