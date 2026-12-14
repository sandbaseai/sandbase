# ScrapeCreators Facebook Comment Replies API: pricing, parameters and code examples

`scrapecreators/facebook-comment-replies` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Get the replies to a comment with cursor-based pagination.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-comment-replies", "feedback_id": "<feedback_id>", "expansion_token": "<expansion_token>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-comment-replies', {'feedback_id': '<feedback_id>', 'expansion_token': '<expansion_token>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-comment-replies", {
  "feedback_id": "<feedback_id>",
  "expansion_token": "<expansion_token>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-comment-replies", sandbase.Params{
	"feedback_id": "<feedback_id>",
	"expansion_token": "<expansion_token>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | The cursor to paginate to the next page.  |
| `feedback_id` | string | yes | The *feedback_id* of the comment. Be careful, this is not the comment id. You can get the feedback_id from the /v1/facebook/post/comments endpoint.  |
| `expansion_token` | string | yes | Pass the comment's complete, fresh expansion_token from /v1/facebook/post/comments with sort=all for unfiltered replies. Do not reuse a token from the Most relevant view.  |

## Details

A list under replies, one row per item. The response also carries success, cursor, has_next_page. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Get the replies to a comment with cursor-based pagination. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"feedback_id": "<feedback_id>", "expansion_token": "<expansion_token>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `feedback_id` | string | Yes | The *feedback_id* of the comment. Be careful, this is not the comment id. You can get the feedback_id from the /v1/facebook/post/comments endpoint. |
| `expansion_token` | string | Yes | Pass the comment's complete, fresh expansion_token from /v1/facebook/post/comments with sort=all for unfiltered replies. Do not reuse a token from the Most relevant view. |
| `cursor` | string | No | The cursor to paginate to the next page. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "replies": [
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
Machine-readable: [`catalog/models/scrapecreators/facebook-comment-replies.json`](../../../catalog/models/scrapecreators/facebook-comment-replies.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-comment-replies
