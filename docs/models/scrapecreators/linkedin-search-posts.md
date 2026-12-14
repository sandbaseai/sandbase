# ScrapeCreators Linkedin Search Posts API: pricing, parameters and code examples

`scrapecreators/linkedin-search-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post details such as description, author, media, images, like count, comment count, and published date when…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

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

This API searches public LinkedIn posts, updates, and Pulse articles matching a specified keyword query. It returns an array of post objects containing engagement metrics, author metadata, text content, media links, and preview comments. Requests require a search query string and accept optional filters for indexing timeframe and pagination cursor.

### Use cases

- Monitor public LinkedIn mentions and discussions around specific brand names or industry terms.
- Track content reach and engagement metrics for trending topics across LinkedIn.
- Aggregate public industry commentary and top comments for sentiment analysis.
- Discover recent posts by filtering search results within specific timeframe windows.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "2",
  "posts": [
    {
      "activityUrn": "urn:li:activity:7536857093148938241",
      "author": {
        "followers": 3201,
        "name": "Luke Waite",
        "url": "https://www.linkedin.com/in/lukedwaite"
      },
      "commentCount": 2,
      "comments": [
        {
          "author": "Alejandro C.",
          "datePublished": "2026-12-13T11:10:54.548Z",
          "id": "7537836444288024576",
          "linkedinUrl": "https://uk.linkedin.com/in/alejandro-c-74241a",
          "publishedTimeAgo": "10h",
          "reactionCount": 1,
          "text": "Luke Waite I really enjoyed this conversation with Edward Fischer. Candid, personal and full of insights that should make us reflect as an industry.\n\nMy favo...",
          "urn": "urn:li:comment:(urn:li:ugcPost:7536857092469510144,7537836444288024576)"
        }
      ],
      "contentUrn": "urn:li:ugcPost:7536857092469510144",
      "datePublished": "2026-12-10T18:19:19.039Z",
      "description": "Four years ago, I read Making Better Coffee: How Maya Farmers and Third-Wave Tastemakers Create Value.\n\nTo this day, it's the only coffee book that has ever ...",
      "image": null,
      "images": [],
      "likeCount": 5,
      "media": "https://dms.licdn.com/playlist/vid/v2/D4E10AQEK9ow23Uw7xw/mp4-720p-30fp-crf28/B4EaJfnLavGkBo-/0/1796900449145?e=2147483647&v=beta&t=A6bcgS4FHFuARqk0DmsfvUR9a...",
      "name": "Four years ago, I read Making Better Coffee: How Maya Farmers and Third-Wave Tastemakers Create Value.\n\nTo this day, it's the only coffee book that has ever ...",
      "thumbnailUrl": "https://media.licdn.com/dms/image/v2/D4E10AQEK9ow23Uw7xw/videocover-high/B4EaJfnLavGkAs-/0/1796900443731?e=2147483647&v=beta&t=H_C5vWO32p7U5OVJAbsN14GmcI9kHt...",
      "uploadDate": "2026-12-10T18:19:19.039Z",
      "url": "https://www.linkedin.com/posts/lukedwaite_four-years-ago-i-read-making-better-coffee-activity-7536857093148938241-QR70"
    }
  ],
  "query": "coffee",
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | The pagination token string to pass into subsequent requests to retrieve the next page of results. |
| `posts[].activityUrn` | The LinkedIn URN identifier for the activity or post. |
| `posts[].author.name` | The display name of the LinkedIn member or entity who published the post. |
| `posts[].author.followers` | The total follower count of the post author at the time of scraping. |
| `posts[].likeCount` | The total number of reactions or likes received by the post. |
| `posts[].commentCount` | The total count of comments submitted on the post. |
| `posts[].datePublished` | The timestamp when the post was published, formatted as an ISO 8601 string. |
| `posts[].description` | The primary text body content of the LinkedIn post. |
| `posts[].media` | The direct URL to the primary attached media file, such as a video stream or image. |
| `posts[].comments[].text` | The textual body of a comment left on the post. |

### Notes

- Pagination uses the returned `cursor` string value; passing a cursor value of 12 or higher triggers a 400 Bad Request error.
- The `date_posted` parameter only accepts specific window values (`last-hour`, `last-day`, `last-week`, `last-month`, `last-year`), and provider rejects alternatives like `past-week` or `past-day`.
- To retrieve individual post details by URL or ID instead of searching, use [scrapecreators/linkedin-post](/apis/scrapecreators/linkedin-post).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/linkedin-search-posts.json`](../../../catalog/models/scrapecreators/linkedin-search-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/linkedin-search-posts
