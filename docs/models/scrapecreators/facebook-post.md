# ScrapeCreators Facebook Post API: pricing, parameters and code examples

`scrapecreators/facebook-post` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Retrieves a single public Facebook post or reel by URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-post", "url": "<url>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-post', {'url': '<url>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-post", {
  "url": "<url>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-post", sandbase.Params{
	"url": "<url>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The URL of the post to get.  |
| `cache_max_age` | string |  | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the…  |

## Details

One object. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Retrieves a single public Facebook post or reel by URL. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "<url>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The URL of the post to get. |
| `cache_max_age` | string | No | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the Caching page for details. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "success": false,
  "post_id": "<post_id>",
  "shared_post_id": "<shared_post_id>",
  "shared_post_url": "<shared_post_url>",
  "like_count": 0,
  "comment_count": 0,
  "share_count": 0,
  "view_count": 0,
  "description": "<description>",
  "creation_time": "<creation_time>",
  "feedback_id": "<feedback_id>",
  "url": "<url>"
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-post.json`](../../../catalog/models/scrapecreators/facebook-post.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-post
