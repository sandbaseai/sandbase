# Influencers.club Youtube Creator Posts API: pricing, parameters and code examples

`influencers-club/youtube-creator-posts` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/youtube-creator-posts", "url": "https://www.youtube.com/@mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/youtube-creator-posts', {'url': 'https://www.youtube.com/@mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/youtube-creator-posts", {
  "url": "https://www.youtube.com/@mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/youtube-creator-posts", sandbase.Params{
	"url": "https://www.youtube.com/@mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/youtube-creator-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported.  |
| `count` | number |  | Count.  |
| `pagination_token` | string |  | pagination token  |

## Details

This endpoint returns a list of published YouTube videos and posts for a given creator profile. It requires the creator's canonical YouTube channel URL, with optional parameters to limit the return count or pass a pagination token for additional pages.

### Use cases

- Tracking a YouTube creator's recent video uploads, descriptions, and titles.
- Auditing video engagement performance across view, like, and comment counts.
- Collecting thumbnail image assets across multiple resolutions for display in a content dashboard.
- Ingesting historical YouTube video identifiers for deep-dive analysis using the [influencers-club/youtube-video-details](/apis/influencers-club/youtube-video-details) endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/youtube-creator-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/@mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported. |
| `count` | number | No | Count. |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "items": [
      {
        "caption": "MKBHQ Internet",
        "device_timestamp": 1796841607000000,
        "engagement": {
          "comments": 1727,
          "likes": 63693,
          "views": 1873269
        },
        "image_versions": null,
        "media_id": null,
        "media_type": 1,
        "media_url": "https://www.youtube.com/watch?v=E-LHnS-93Do",
        "pk": "E-LHnS-93Do",
        "taken_at": 1796841607,
        "thumbnails": {
          "default": "https://i.ytimg.com/vi/E-LHnS-93Do/default.jpg",
          "high": "https://i.ytimg.com/vi/E-LHnS-93Do/hqdefault.jpg",
          "maxres": "https://i.ytimg.com/vi/E-LHnS-93Do/maxresdefault.jpg",
          "medium": "https://i.ytimg.com/vi/E-LHnS-93Do/mqdefault.jpg",
          "standard": "https://i.ytimg.com/vi/E-LHnS-93Do/sddefault.jpg"
        },
        "title": "10Gbps!",
        "url": "https://www.youtube.com/watch?v=E-LHnS-93Do",
        "user": {
          "full_name": null,
          "pk": "UCBJycsmduvYEL83R_U4JriQ",
          "profile_pic_url": null,
          "username": "Marques Brownlee"
        }
      }
    ],
    "more_available": true,
    "next_token": "EAAaHlBUOkNCNGlFREl5UVRnMVJVTkdOalkyTWpCRk5rSQ",
    "num_results": 30,
    "status": "ok"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.items[].pk` | The unique YouTube video identifier string. |
| `result.items[].title` | The title of the YouTube video. |
| `result.items[].caption` | The text description or caption published with the video. |
| `result.items[].taken_at` | The publication date and time represented as a Unix timestamp in seconds. |
| `result.items[].engagement.views` | Total view count recorded for the video. |
| `result.items[].engagement.likes` | Total number of likes received on the video. |
| `result.items[].engagement.comments` | Total number of user comments posted on the video. |
| `result.items[].thumbnails.maxres` | The direct URL to the maximum resolution video thumbnail image. |
| `result.items[].user.pk` | The unique channel identifier for the YouTube creator. |
| `result.next_token` | The cursor string to pass into `pagination_token` to retrieve the next page of results. |

### Notes

- The `url` field requires a canonical YouTube channel URL (such as `https://www.youtube.com/@mkbhd`); short URLs are not supported.
- Pagination is handled manually by taking the string from `result.next_token` and passing it into the `pagination_token` parameter on subsequent calls when `result.more_available` is true.
- Certain profile metadata fields such as `user.full_name` and `user.profile_pic_url` may return as null in the response.
- For creator-level audience metrics and demographics, consult [influencers-club/youtube-creator-enrich](/apis/influencers-club/youtube-creator-enrich).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.016 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/youtube-creator-posts.json`](../../../catalog/models/influencers-club/youtube-creator-posts.json) · Store page: https://www.sandbase.ai/model/influencers-club/youtube-creator-posts
