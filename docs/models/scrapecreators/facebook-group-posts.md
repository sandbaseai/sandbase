# ScrapeCreators Facebook Group Posts API: pricing, parameters and code examples

`scrapecreators/facebook-group-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches posts from a public Facebook group, limited to 3 posts per page due to API limitations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-group-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-group-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-group-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-group-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-group-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | The URL of the group.  |
| `cursor` | string |  | The cursor to paginate to the next page.  |
| `sort_by` | string |  | How to sort the posts. Defaults to CHRONOLOGICAL.  |
| `group_id` | string |  | The ID of the group.  |

## Details

This API retrieves posts and engagement metrics from public Facebook groups using a group URL or group ID. It returns a paginated list of posts with author details, text content, media URLs, timestamps, and reaction counts. You can optionally sort results chronologically or by top posts.

### Use cases

- Tracking member discussions and recurring topics within niche community groups.
- Monitoring brand mentions and feedback across public industry forums.
- Extracting image links and post captions from public photography and hobby groups.
- Analyzing post frequency and reaction distributions in competitor-run communities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-group-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/groups/naturephotography"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | The URL of the group. |
| `group_id` | string | No | The ID of the group. |
| `sort_by` | string | No | How to sort the posts. Defaults to CHRONOLOGICAL. |
| `cursor` | string | No | The cursor to paginate to the next page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "AQHTOdEEIDYwyZcaIf8s7-_4Sa5S-mc47Z2lQjUpmg9P8j8jP7o9mQffAveIvmH43Fd4S02ibm-aDrhnJWDmnwUGsg:eyIwIjoxNzk3MjYzMjE5LCIxIjo3NjgyLCIzIjoxLCI0IjoxLCI1IjoyLCI2IjotMS...",
  "posts": [
    {
      "author": {
        "__typename": "User",
        "id": "100004409144372",
        "name": "Ayahe Azzira",
        "short_name": "Ayahe"
      },
      "commentCount": 0,
      "creation_time": "2026-07-27T02:56:30.000Z",
      "id": "2573154383121606",
      "image": "https://scontent-bos5-1.xx.fbcdn.net/v/t39.30808-6/758830787_3514594738697463_8972400827800752017_n.jpg?stp=dst-jpg_tt6&cstp=mx1080x821&ctp=s1080x821&_nc_cat...",
      "is_paid_partnership": null,
      "publishTime": 1785120990,
      "reactionCount": 0,
      "reaction_counts": {
        "anger": 0,
        "care": 0,
        "confused": 0,
        "haha": 0,
        "like": 0,
        "love": 0,
        "pride": 0,
        "sad": 0,
        "thankful": 0,
        "wow": 0
      },
      "shared_post_id": null,
      "shared_post_url": null,
      "text": null,
      "topComments": [],
      "url": "https://www.facebook.com/groups/aphotograph/permalink/2573154383121606/",
      "videoDetails": {},
      "videoViewCount": null
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `posts[].id` | Unique numeric string identifier for the Facebook group post. |
| `posts[].creation_time` | Post publication timestamp in ISO 8601 UTC format. |
| `posts[].publishTime` | Post publication timestamp in seconds since Unix epoch. |
| `posts[].author.name` | Full display name of the user who published the post. |
| `posts[].text` | Text content and hashtags in the post body, or null if no caption was provided. |
| `posts[].image` | Direct URL to the image attached to the post. |
| `posts[].reactionCount` | Total count of all user reactions on the post. |
| `posts[].reaction_counts.like` | Number of standard 'like' reactions received by the post. |
| `posts[].commentCount` | Total number of comments left on the post. |
| `cursor` | Opaque pagination token string to pass into the cursor parameter for the next page of results. |

### Notes

- Each page returns up to 3 posts; pass the returned cursor string into subsequent requests to fetch additional pages.
- Sort order can be controlled with the sort_by parameter, which defaults to CHRONOLOGICAL and accepts TOP_POSTS.
- To extract discussion threads on a specific post, pass the post URL to [scrapecreators/facebook-post-comments](/apis/scrapecreators/facebook-post-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-group-posts.json`](../../../catalog/models/scrapecreators/facebook-group-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-group-posts
