# Influencers.club Tiktok Creator Posts API: pricing, parameters and code examples

`influencers-club/tiktok-creator-posts` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/tiktok-creator-posts", "url": "https://www.tiktok.com/@khaby.lame"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/tiktok-creator-posts', {'url': 'https://www.tiktok.com/@khaby.lame'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/tiktok-creator-posts", {
  "url": "https://www.tiktok.com/@khaby.lame"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/tiktok-creator-posts", sandbase.Params{
	"url": "https://www.tiktok.com/@khaby.lame",
})
```

Same call via the path form: `POST /v1/api/influencers-club/tiktok-creator-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported.  |
| `count` | number |  | Count.  |
| `pagination_token` | string |  | pagination token  |

## Details

This API retrieves a list of published TikTok videos and metadata for a specific creator. It requires a canonical TikTok profile URL, with optional parameters to adjust post count and pass pagination tokens. Each record includes video captions, direct media links, engagement metrics, and basic author info.

### Use cases

- Track engagement metrics like views, likes, and comments on recent TikTok uploads.
- Archive video captions and direct TikTok CDN media URLs for a target account.
- Monitor branded partner campaigns and hashtag usage across an influencer's timeline.
- Ingest raw post feeds to build historical content performance timelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/tiktok-creator-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@khaby.lame"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported. |
| `count` | number | No | Count. |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "items": [
      {
        "caption": "Less explaining. More creating. \n Try @adobefirefly for free today. #adobepartner ",
        "device_timestamp": 1796416681000000,
        "engagement": {
          "comments": 3522,
          "likes": 81660,
          "views": 1498429
        },
        "image_versions": null,
        "media_id": "7715566325514489118",
        "media_type": 2,
        "media_url": "https://v16m.tiktokcdn-eu.com/10866d533b0dde93230aa3a8600561f3/6b215d2b/video/tos/alisg/tos-alisg-ve-37c799-sg/o0gcb1oejWIeIqIQCUGmWHLmXacJAACQflZLII/?a=1233...",
        "pk": "7715566325514489118",
        "taken_at": 1796416681,
        "thumbnails": {},
        "title": null,
        "url": "https://www.tiktok.com/@khaby.lame/video/7715566325514489118?lang=en",
        "user": {
          "full_name": null,
          "pk": "",
          "profile_pic_url": "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/08987e23b94057953fd4f1738694bf5f~tplv-tiktokx-cropcenter:300:300.jpeg?dr=10397&refresh_token=v3_...",
          "username": "khaby.lame"
        }
      }
    ],
    "more_available": true,
    "next_token": "1782405053766",
    "num_results": 30,
    "status": "ok"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.items[].caption` | The text description and hashtags included with the TikTok video. |
| `result.items[].engagement.views` | The total number of views the video has accumulated. |
| `result.items[].engagement.likes` | The total number of user likes on the video. |
| `result.items[].engagement.comments` | The total number of comments posted to the video. |
| `result.items[].media_url` | The direct TikTok CDN URL linking to the raw video file. |
| `result.items[].taken_at` | The publication timestamp of the post represented in Unix seconds. |
| `result.items[].user.username` | The TikTok username handle of the creator who published the video. |
| `result.more_available` | A boolean indicating whether additional pages of posts are available to fetch. |
| `result.next_token` | The pagination cursor string to pass into subsequent requests as pagination_token. |

### Notes

- The url parameter must be a canonical profile link like https://www.tiktok.com/@username; shortened URLs are not supported.
- Pagination is manual: supply the string from result.next_token into pagination_token on subsequent calls while result.more_available is true.
- To analyze a specific TikTok post in greater detail instead of listing a creator's feed, use [influencers-club/tiktok-video-details](/apis/influencers-club/tiktok-video-details).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.016 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/tiktok-creator-posts.json`](../../../catalog/models/influencers-club/tiktok-creator-posts.json) · Store page: https://www.sandbase.ai/model/influencers-club/tiktok-creator-posts
