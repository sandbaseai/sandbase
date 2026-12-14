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

This API retrieves comments and reaction breakdowns for a Facebook post or reel. It requires either a Facebook post URL via the url parameter or a feedback_id obtained from the post endpoint. It supports cursor-based pagination and comment sorting options.

### Use cases

- Analyze user sentiment and feedback on public brand updates or product announcements.
- Monitor reaction breakdowns and engagement volume across high-traffic Facebook reels.
- Audit public comments for community moderation, brand safety, or spam detection.
- Collect top-level comment threads and author metadata for audience research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/zuck/posts/10102577175875681"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "attachments": [],
      "author": {
        "gender": "MALE",
        "id": "100000776349578",
        "name": "Rockman Gibbs",
        "profile_picture": "https://scontent-sea5-1.xx.fbcdn.net/v/t39.30808-1/314736958_5594862160549607_6813966805720100594_n.jpg?stp=c828.0.1088.1088a_cp0_dst-jpg_s64x64_tt6&_nc_cat=...",
        "short_name": "Rockman"
      },
      "created_at": "2016-01-03T22:48:26.000Z",
      "expansion_token": "MjoxNzk3MjY2MDk0OgGABVY_wvDZDytf-1X078uSbiC90hsCtw37nREMWCiBwiGPpWz5xh4FiGR2-OScGsKeM0iuFK0hQfzsZ414Mdo5J05f7P4RDVA0tmzk_WIkWskHclALsAQ2oPTx_lxr0V-4b8HU1X5ns...",
      "feedback_id": "ZmVlZGJhY2s6cGZiaWQwQjhYOGFVS0JiQnM4dlBjWGp4dnQ3bXlzWUxRdFBBWFNxalpNQ0FVNnhvVlJTdWNITTFOMWU4dENkcDhvTFNaS0NMRXRDeHdoZ3RjZkFzNlNDWWFCRUhYcXBlRkw4RHBpY1Y1am9s",
      "id": "Y29tbWVudDoxMDEwMjU3NzE3NTg3NTY4MV8xMDEwMjU3NzE4MTkwMzYwMQ==",
      "reaction_count": 24,
      "reactions": {
        "anger": 0,
        "care": 0,
        "confused": 0,
        "haha": 0,
        "like": 24,
        "love": 0,
        "pride": 0,
        "sad": 0,
        "thankful": 0,
        "wow": 0
      },
      "reply_count": 14,
      "text": "Make your own videogame Mark"
    }
  ],
  "cursor": "MToxNzk3MjY2MDk0OgGALx40wSEFZ-uJNoLP0AQ5JEiq8fFndqs3Nu9aCjsvawzd4-QFKqGMyQMyeDX5SXnEaDorfVI8GWsqsp3zkvCmDCiOD15L9nK4yfm2xcMjH-IzOXh2ziPkE35ilo5ogJm2LdzHDCaMb...",
  "has_next_page": true,
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments[].id` | The unique base64-encoded identifier for the comment. |
| `comments[].text` | The text content of the comment. |
| `comments[].created_at` | The timestamp when the comment was published, formatted in ISO 8601 UTC. |
| `comments[].author.name` | The display name of the user who published the comment. |
| `comments[].author.id` | The Facebook user identifier for the comment author. |
| `comments[].reaction_count` | The total count of all reactions received by the comment. |
| `comments[].reactions.like` | The specific number of 'Like' reactions received by the comment. |
| `comments[].reply_count` | The total count of direct replies posted to the comment. |
| `cursor` | An opaque string token used to fetch the next page of comments. |
| `has_next_page` | A boolean indicating whether additional comment pages exist. |

### Notes

- Supplying feedback_id instead of url significantly speeds up request execution; you can retrieve this value from [scrapecreators/facebook-post](/apis/scrapecreators/facebook-post).
- Pagination is handled using the cursor string returned in the response, and you must maintain the same sort value across paginated requests.
- The sort parameter defaults to most_relevant, which may omit certain items; pass sort=all to request Facebook's broader, unfiltered view.
- To retrieve nested discussion threads under a specific comment, query [scrapecreators/facebook-comment-replies](/apis/scrapecreators/facebook-comment-replies) using the comment's feedback_id.
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-post-comments.json`](../../../catalog/models/scrapecreators/facebook-post-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-post-comments
