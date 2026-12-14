# ScrapeCreators Bluesky Post API: pricing, parameters and code examples

`scrapecreators/bluesky-post` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a single Bluesky post by URL, returning the post's record text, author info, embed content, replyCount, repostCount, likeCount, and quoteCount.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/bluesky-post", "url": "<url>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/bluesky-post', {'url': '<url>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/bluesky-post", {
  "url": "<url>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/bluesky-post", sandbase.Params{
	"url": "<url>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/bluesky-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky post URL.  |

## Details

This API retrieves data for an individual Bluesky post using its URL. It returns post information including the record text, author metadata, media embeds, and engagement metrics such as reply, repost, like, and quote counts. Requests require a JSON payload specifying the post URL.

### Use cases

- Track engagement metrics like repost and like counts on specific Bluesky announcements over time.
- Archive post text and media embed metadata from Bluesky for compliance or record-keeping.
- Extract author profile details and post text to monitor brand mentions and sentiment.
- Enrich social listening pipelines with engagement stats from individual Bluesky publications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/bluesky-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "<url>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky post URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `success` | Boolean indicating whether the post retrieval was successful. |

### Notes

- The request body requires a valid Bluesky post URL passed in the url parameter.
- The endpoint returns data for a single post and does not use pagination.
- To retrieve an account's recent post feed instead of a single post, use [scrapecreators/bluesky-user-posts](/apis/scrapecreators/bluesky-user-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/bluesky-post.json`](../../../catalog/models/scrapecreators/bluesky-post.json) · Store page: https://www.sandbase.ai/model/scrapecreators/bluesky-post
