# ScrapeCreators Instagram Post Comments API: pricing, parameters and code examples

`scrapecreators/instagram-post-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Retrieves comments on a public Instagram post or reel.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-post-comments", "url": "https://www.instagram.com/p/CmUv48DLvxd/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-post-comments', {'url': 'https://www.instagram.com/p/CmUv48DLvxd/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-post-comments", {
  "url": "https://www.instagram.com/p/CmUv48DLvxd/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-post-comments", sandbase.Params{
	"url": "https://www.instagram.com/p/CmUv48DLvxd/",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The URL of the post or reel to get comments from.  |
| `cursor` | string |  | The cursor to get more comments. Get 'cursor' from previous response.  |

## Details

This API retrieves comments from a public Instagram post or reel given its URL. Each response returns a list of comments, author profile details, engagement counts, and a pagination cursor for subsequent pages.

### Use cases

- Analyze user sentiment and feedback on brand marketing posts or product announcements.
- Monitor incoming comments on promotional campaigns to detect user inquiries and spam.
- Collect engagement metrics and user reaction text for social media analytics reports.
- Identify active or verified users interacting with specific Instagram reels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/p/CmUv48DLvxd/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The URL of the post or reel to get comments from. |
| `cursor` | string | No | The cursor to get more comments. Get 'cursor' from previous response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comment_count": 2264553,
  "comments": [
    {
      "child_comment_count": null,
      "comment_like_count": 0,
      "created_at": "2026-12-14T15:46:50.000Z",
      "id": "18086615315549441",
      "text": "🔥🔥🔥",
      "user": {
        "id": "69208040848",
        "is_unpublished": false,
        "is_verified": false,
        "pk": "69208040848",
        "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/v/t51.89012-19/573323465_1219825463302212_7278921664109726296_n.png?stp=dst-jpg_tt6&_nc_cat=1&ig_cache_key=YW5vbnltb...",
        "username": "04_lucazoria__"
      }
    }
  ],
  "cursor": "AQHTjbm6N1_TcyEhQBo1zEt3qcgQoTJE6YJPL4Knqb1Hv6BtuIcZ7GhbB96Y-msx3xm8w8J3TiLlHpYechH5JpzQyQ",
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comment_count` | The total number of comments associated with the Instagram post or reel. |
| `comments[].id` | The unique numeric identifier of the individual comment as a string. |
| `comments[].text` | The full text content of the comment, including emojis. |
| `comments[].created_at` | The timestamp indicating when the comment was posted, formatted in ISO 8601 UTC. |
| `comments[].comment_like_count` | The number of likes received by the comment. |
| `comments[].child_comment_count` | The count of nested replies to this comment, or null if replies are not tracked. |
| `comments[].user.id` | The unique numeric identifier of the user who published the comment. |
| `comments[].user.username` | The Instagram handle of the commenter. |
| `comments[].user.is_verified` | A boolean indicating whether the commenter has a verified Instagram account badge. |
| `cursor` | An opaque pagination string to pass into the next request to fetch the following page of comments. |

### Notes

- Provide the full Instagram URL of a post or reel in the `url` field.
- Pass the returned `cursor` string into subsequent requests under the `cursor` property to iterate through pages of comments.
- To retrieve post-level metadata rather than comments, use the [scrapecreators/instagram-post](/apis/scrapecreators/instagram-post) endpoint.
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-post-comments.json`](../../../catalog/models/scrapecreators/instagram-post-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-post-comments
