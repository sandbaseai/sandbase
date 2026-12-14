# ScrapeCreators Instagram Hashtag Posts API: pricing, parameters and code examples

`scrapecreators/instagram-hashtag-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date filters, and pagination.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-hashtag-posts", "hashtag": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-hashtag-posts', {'hashtag': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-hashtag-posts", {
  "hashtag": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-hashtag-posts", sandbase.Params{
	"hashtag": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-hashtag-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | The cursor returned by the previous response. It is the next Google results page number and cannot exceed 11; cursor 12 or greater returns a 400 response.  |
| `hashtag` | string | yes | The hashtag to search for. Include or omit the #.  |
| `media_type` | string |  | Use all to search public posts and reels, or reels to only return reels. Defaults to all.  |
| `date_posted` | string |  | Only return Google-indexed posts found in this relative window.  |

## Details

A list under posts, one row per item. The response also carries success, hashtag, media_type, cursor. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date filters, and pagination. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-hashtag-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hashtag": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `hashtag` | string | Yes | The hashtag to search for. Include or omit the #. |
| `date_posted` | string | No | Only return Google-indexed posts found in this relative window. |
| `media_type` | string | No | Use all to search public posts and reels, or reels to only return reels. Defaults to all. |
| `cursor` | string | No | The cursor returned by the previous response. It is the next Google results page number and cannot exceed 11; cursor 12 or greater returns a 400 response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "id": "<id>",
      "__typename": "<__typename>",
      "shortcode": "<shortcode>",
      "url": "<url>",
      "caption": "<caption>",
      "thumbnail_src": "<thumbnail_src>",
      "display_url": "<display_url>",
      "video_url": "<video_url>",
      "has_audio": false,
      "accessibility_caption": "<accessibility_caption>",
      "product_type": "<product_type>",
      "video_duration": 0,
      "clips_music_attribution_info": {},
      "is_video": false,
      "owner": {},
      "taken_at": "<taken_at>",
      "is_ad": false,
      "like_count": 0,
      "is_affiliate": false,
      "is_paid_partnership": false
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-hashtag-posts.json`](../../../catalog/models/scrapecreators/instagram-hashtag-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-hashtag-posts
