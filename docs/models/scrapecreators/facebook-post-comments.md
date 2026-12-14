# ScrapeCreators Facebook Post Comments API: pricing, parameters and code examples

`scrapecreators/facebook-post-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches comments from a Facebook post or reel with cursor-based pagination.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-post-comments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-post-comments', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-post-comments", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-post-comments", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Facebook post URL (or reel URL).  |
| `sort` | string |  | Defaults to most_relevant, which can filter comments. Set sort=all to request Facebook's unfiltered view; this does not guarantee every counted comment is available.  |
| `cursor` | string |  | Cursor from the previous response to get more comments. Keep the same sort on every cursor page.  |
| `feedback_id` | string |  | Using feedback_id (instead of url) will *really* speed up the request. You can get the feedback_id when you make a request to /v1/facebook/post.  |

## Details

A list under comments, one row per item. The response also carries success, cursor, has_next_page. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches comments from a Facebook post or reel with cursor-based pagination. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | Facebook post URL (or reel URL). |
| `feedback_id` | string | No | Using feedback_id (instead of url) will *really* speed up the request. You can get the feedback_id when you make a request to /v1/facebook/post. |
| `cursor` | string | No | Cursor from the previous response to get more comments. Keep the same sort on every cursor page. |
| `sort` | string | No | Defaults to most_relevant, which can filter comments. Set sort=all to request Facebook's unfiltered view; this does not guarantee every counted comment is available. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "id": "<id>",
      "text": "<text>",
      "created_at": "<created_at>",
      "reply_count": 0,
      "reaction_count": 0,
      "reactions": {},
      "author": {},
      "feedback_id": "<feedback_id>",
      "expansion_token": "<expansion_token>"
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-post-comments.json`](../../../catalog/models/scrapecreators/facebook-post-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-post-comments
