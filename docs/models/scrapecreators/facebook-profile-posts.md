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

This API retrieves public posts from a specified Facebook profile or page, returning up to 3 posts per request. It requires either a Facebook profile URL (`url`) or page ID (`pageId`), and supports cursor-based pagination to fetch additional posts.

### Use cases

- Track recent public updates and announcements published by a brand or organization's Facebook page.
- Monitor engagement metrics including reaction breakdowns, share counts, and comment totals on profile posts.
- Extract media links and video stream URLs from an account's posted content.
- Collect top comments and author metadata associated with specific profile publications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-profile-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/NASA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | Facebook profile URL. |
| `pageId` | string | No | Facebook profile page id. |
| `cursor` | string | No | To paginate through the posts. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "Cg8Ob3JnYW5pY19jdXJzb3IJAAACREFRSFQ5MFZCWW1IRzR6cVBUd1phSDFGQS1NWGI4Q3F3RGdVM3JaT0trbjFfUXdQS0lLY180eVJESk1RYTdYbWl2Wk5wYmJmalpLckw2WWV1LS1TYVZMZlpydEstQ2Mzd...",
  "posts": [
    {
      "author": {
        "__typename": "User",
        "id": "100044561550831",
        "name": "NASA - National Aeronautics and Space Administration",
        "short_name": "NASA - National Aeronautics and Space Administration"
      },
      "commentCount": 65,
      "creation_time": "2026-12-13T17:06:51.000Z",
      "id": "1718054406356595",
      "image": "https://scontent-lga3-3.xx.fbcdn.net/v/t15.5256-10/956756625_4775744309418660_6815327381053021192_n.jpg?_nc_cat=107&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid...",
      "images": [
        "https://scontent-lga3-3.xx.fbcdn.net/v/t15.5256-10/956756625_4775744309418660_6815327381053021192_n.jpg?_nc_cat=107&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid..."
      ],
      "is_paid_partnership": null,
      "parent_publication_time": "2026-12-13T17:06:51.000Z",
      "permalink": "https://www.facebook.com/reel/3009630156042088/",
      "publishTime": 1797181611,
      "reactionCount": 1898,
      "reaction_counts": {
        "anger": 1,
        "care": 27,
        "confused": 0,
        "haha": 3,
        "like": 1601,
        "love": 258,
        "pride": 0,
        "sad": 1,
        "thankful": 0,
        "wow": 7
      },
      "share_count": 181,
      "text": "Our exploration of space and air expands our knowledge and positively affects America's economy, jobs, and quality of life.\n\nSee a state-by-state report of t...",
      "topComments": [
        {
          "author": {
            "gender": "UNKNOWN",
            "id": "61589333804565",
            "name": "HomeownerPal",
            "url": "https://www.facebook.com/HomeownerPal"
          },
          "id": "Y29tbWVudDoxNzE4MDU0NDA2MzU2NTk1XzU3MDEzNjQ0ODAwODg2NjA=",
          "publishTime": 1797186270,
          "text": "Watching those engines light up makes every service upgrade I've ever done feel like changing a nightlight."
        }
      ],
      "url": "https://www.facebook.com/reel/3009630156042088/",
      "videoDetails": {
        "hdUrl": "https://video-lga3-1.xx.fbcdn.net/o1/v/t2/f2/m366/AQPYnH218ILSboF4DIybZeCKKZB39xIvJfQVVIL1uLJ58Oi53Uz0XiD9ldVkVHB_8L48hKMThmWGO3PmtybBmGY2nUOmNCuGsMtTI7tCTTc...",
        "sdUrl": "https://video-lga3-2.xx.fbcdn.net/o1/v/t2/f2/m412/AQOGDdgWbUBbdtpfE7ms6pR3cIUQmQdPfBa29KPMr6gxpY9h892y1sOxMZeT7cv9m-MfCztBI6Obfj7d6lfrvnJMpqYeKddKTlBdNPBVeg....",
        "thumbnailUrl": "https://scontent-lga3-3.xx.fbcdn.net/v/t15.5256-10/956756625_4775744309418660_6815327381053021192_n.jpg?_nc_cat=107&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid..."
      },
      "videoViewCount": 110520
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination token to pass as the `cursor` parameter in the next request to retrieve the next page of posts. |
| `posts[].id` | Unique numeric string identifier for the Facebook post. |
| `posts[].text` | The main text content and caption of the post. |
| `posts[].creation_time` | Post publication timestamp formatted as an ISO 8601 UTC date string. |
| `posts[].reaction_counts` | Object containing counts broken down by reaction type, such as like, love, haha, wow, sad, and anger. |
| `posts[].share_count` | Total integer count of times the post has been shared. |
| `posts[].videoDetails.hdUrl` | Direct URL for the high-definition video file when the post contains video content. |
| `posts[].topComments[].text` | The textual body of a highlighted top comment on the post. |

### Notes

- Responses are capped at 3 posts per page; pass the returned `cursor` string into subsequent requests to paginate through older posts.
- Provide either `url` (e.g., `https://www.facebook.com/NASA`) or `pageId` to target the profile.
- To retrieve individual post details or full comment threads, use [scrapecreators/facebook-post](/apis/scrapecreators/facebook-post) or [scrapecreators/facebook-post-comments](/apis/scrapecreators/facebook-post-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-profile-posts.json`](../../../catalog/models/scrapecreators/facebook-profile-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-profile-posts
