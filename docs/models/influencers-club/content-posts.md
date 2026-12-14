# Influencers.club Content Posts API: pricing, parameters and code examples

`influencers-club/content-posts` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.02 per call · **Modes:** sync

Creator Posts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.02)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/content-posts", "platform": "instagram", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/content-posts', {'platform': 'instagram', 'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/content-posts", {
  "platform": "instagram",
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/content-posts", sandbase.Params{
	"platform": "instagram",
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/influencers-club/content-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | number |  | Count.  |
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |
| `pagination_token` | string |  | pagination token  |

## Details

This API retrieves published content posts for a given creator profile across supported social platforms. It requires specifying the target platform and creator handle, with optional parameters for result count and pagination tokens. The response provides a list of posts alongside engagement statistics, media URLs, timestamps, and author metadata.

### Use cases

- Track engagement metrics like likes, comments, and views across a creator's recent social posts.
- Archive post captions, direct URLs, and media assets for specific social media accounts.
- Monitor publishing frequency and post timestamps for creator performance audits.
- Fetch historical content feeds page by page using cursor-based pagination tokens.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/content-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `pagination_token` | string | No | pagination token |
| `platform` | string | Yes | Platform. |
| `handle` | string | Yes | Handle. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "items": [
      {
        "caption": "The Nancy Grace Roman Space Telescope’s first images are here! Scroll through to see these seven breathtaking images, starting with the Carina Nebula Complex...",
        "device_timestamp": 1796671870000000,
        "engagement": {
          "comments": 6235,
          "likes": 1333355,
          "views": 0
        },
        "image_versions": null,
        "media_id": "4047108283276563394",
        "media_type": 8,
        "media_url": "https://scontent-lga3-3.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
        "pk": "4047129633062088525",
        "taken_at": 1796671870,
        "thumbnails": {},
        "title": null,
        "url": "https://instagram.com/p/DgqSvVqn29N",
        "user": {
          "full_name": null,
          "pk": "",
          "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBL...",
          "username": "nasa"
        }
      }
    ],
    "more_available": true,
    "next_token": "ih1.eyJ1IjoiNTI4ODE3MTUxIiwicCI6IjE3ODQxNDAxNDc0NTM4MjYyIiwibiI6Im5hc2EiLCJ2Ijp0cnVlLCJwaWMiOiJodHRwczovL3Njb250ZW50LWxnYTMtMi5jZG5pbnN0YWdyYW0uY29tL3YvdDUxL...",
    "num_results": 12,
    "status": "ok"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.items[].caption` | The text caption or description accompanying the published post. |
| `result.items[].taken_at` | The publication date and time represented as a Unix epoch timestamp in seconds. |
| `result.items[].engagement.likes` | The total number of likes received by the post. |
| `result.items[].engagement.comments` | The total number of comments submitted on the post. |
| `result.items[].engagement.views` | The total view count recorded for the post. |
| `result.items[].media_url` | The direct URL hosting the post's primary image or video asset. |
| `result.items[].url` | The permalink pointing to the post on the source platform. |
| `result.items[].user.username` | The social media handle of the account that authored the post. |
| `result.more_available` | A boolean indicating whether additional posts are available for retrieval. |
| `result.next_token` | The pagination cursor string to supply in subsequent requests as pagination_token. |

### Notes

- Pagination is manual: when result.more_available is true, pass result.next_token into the pagination_token parameter of the next call.
- Optional fields like image_versions, title, and user.full_name may return null or empty objects depending on the post and platform.
- To retrieve comprehensive metrics or deeper metadata for a specific post discovered here, query [influencers-club/content-details](/apis/influencers-club/content-details).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/content-posts.json`](../../../catalog/models/influencers-club/content-posts.json) · Store page: https://www.sandbase.ai/model/influencers-club/content-posts
