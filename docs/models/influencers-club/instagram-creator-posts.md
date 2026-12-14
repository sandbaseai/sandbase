# Influencers.club Instagram Creator Posts API: pricing, parameters and code examples

`influencers-club/instagram-creator-posts` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.016 per call · **Modes:** sync

Creator Posts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.016)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/instagram-creator-posts", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/instagram-creator-posts', {'url': 'https://www.instagram.com/mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/instagram-creator-posts", {
  "url": "https://www.instagram.com/mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/instagram-creator-posts", sandbase.Params{
	"url": "https://www.instagram.com/mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/instagram-creator-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported.  |
| `count` | number |  | Count.  |
| `pagination_token` | string |  | pagination token  |

## Details

The Instagram Creator Posts API retrieves published posts and engagement metrics for a given Instagram profile. It requires a canonical Instagram profile URL and accepts optional parameters for count limits and pagination tokens. Responses return an array of post objects containing direct media URLs, captions, timestamps, and interaction counts.

### Use cases

- Collecting recent post engagement metrics such as likes, comments, and views for influencer performance evaluation.
- Archiving captions, permalinks, and media assets published by specific Instagram creators.
- Monitoring brand mentions, hashtags, and promotional disclosures across a creator's recent feed.
- Sequentially ingesting historical creator posts using cursor-based pagination tokens.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/instagram-creator-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported. |
| `count` | number | No | Count. |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "items": [
      {
        "caption": "10Gbps!",
        "device_timestamp": 1796841771000000,
        "engagement": {
          "comments": 1434,
          "likes": 134575,
          "views": 2099195
        },
        "image_versions": null,
        "media_id": "4048554089892649536",
        "media_type": 2,
        "media_url": "https://scontent-iad3-1.cdninstagram.com/o1/v/t2/f2/m86/AQP9OCTkV83gtXqf2IV_cMGwi-rRFaRl8kJrgR8T2F1j-iCkNn7P7XVWdeaLluY2sAXVGLW1cO2jns1L4fsFft2I2RPs1YD3xG4PL...",
        "pk": "4048554089892649536",
        "taken_at": 1796841771,
        "thumbnails": {},
        "title": null,
        "url": "https://instagram.com/p/DgvWn6eAZpA",
        "user": {
          "full_name": null,
          "pk": "",
          "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/587817368_18545874469015447_3745195562993032801_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key...",
          "username": "mkbhd"
        }
      }
    ],
    "more_available": true,
    "next_token": "ih1.eyJ1IjoiMjg5NDM0NDYiLCJwIjoiMTc4NDE0MDA0NjMzODA0NTIiLCJuIjoibWtiaGQiLCJ2Ijp0cnVlLCJwaWMiOiJodHRwczovL3Njb250ZW50LWlhZDMtMS5jZG5pbnN0YWdyYW0uY29tL3YvdDUxL...",
    "num_results": 12,
    "status": "ok"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.items[].caption` | The text caption attached to the post. |
| `result.items[].taken_at` | Unix timestamp in seconds indicating when the post was published. |
| `result.items[].media_type` | Numeric identifier representing the content format, such as video, image, or carousel. |
| `result.items[].media_url` | Direct CDN URL to the primary media asset. |
| `result.items[].url` | Canonical web URL pointing to the post on Instagram. |
| `result.items[].engagement.likes` | Total count of likes on the post. |
| `result.items[].engagement.comments` | Total count of comments on the post. |
| `result.items[].engagement.views` | Total video view count, or 0 for static photo posts. |
| `result.more_available` | Boolean indicating whether further pages of posts can be retrieved. |
| `result.next_token` | Pagination token string to pass into subsequent requests to fetch the next page of results. |

### Notes

- The url parameter requires a canonical profile URL (e.g., https://www.instagram.com/username); short links are unsupported.
- Pagination is explicit: pass the result.next_token value into pagination_token on your next request when result.more_available is true.
- To retrieve individual post data directly from a post URL rather than a profile feed, refer to [influencers-club/instagram-post-details](/apis/influencers-club/instagram-post-details).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.016 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/instagram-creator-posts.json`](../../../catalog/models/influencers-club/instagram-creator-posts.json) · Store page: https://www.sandbase.ai/model/influencers-club/instagram-creator-posts
