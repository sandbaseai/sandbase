# ScrapeCreators Threads Post API: pricing, parameters and code examples

`scrapecreators/threads-post` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a single Threads post by URL, returning the post's caption, like_count, view_counts, reshare_count, direct_reply_count, image_versions2, text_post_app_info, and taken_at.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/threads-post", "url": "https://www.threads.net/@nasa/post/DgptMiuCZ1h"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/threads-post', {'url': 'https://www.threads.net/@nasa/post/DgptMiuCZ1h'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/threads-post", {
  "url": "https://www.threads.net/@nasa/post/DgptMiuCZ1h"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/threads-post", sandbase.Params{
	"url": "https://www.threads.net/@nasa/post/DgptMiuCZ1h",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/threads-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The URL of the post to get.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `cache_max_age` | string |  | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the…  |

## Details

This API retrieves metadata, engagement statistics, media information, and reply threads for a single Threads post using its full URL. It returns structured details including post text, author profiles, like counts, and embedded reply media. Optional parameters allow returning a trimmed payload or reading from recent cache.

### Use cases

- Extract captions, engagement metrics, and timestamps for specific Threads posts.
- Monitor top replies and user interactions under a designated Threads thread.
- Verify the presence and URLs of media assets such as images or GIFs in a post.
- Archive historical Threads content alongside author profile data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/threads-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.threads.net/@nasa/post/DgptMiuCZ1h"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The URL of the post to get. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |
| `cache_max_age` | string | No | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the Caching page for details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "__isXDTTextAppMediaInterface": "XDTMediaDict",
      "accessibility_caption": null,
      "additional_like_count": null,
      "ai_label_info": null,
      "audience": null,
      "audio": null,
      "canonical_url": null,
      "caption": {
        "can_translate": null,
        "has_translation": null,
        "pk": "18114968306630962",
        "text": "Get it? Watch this SPACE!",
        "text_translation": null
      },
      "caption_add_on": null,
      "caption_is_edited": false,
      "carousel_media": null,
      "code": "DgptVYNhmuD",
      "detected_language": "en",
      "fbid": "18114968300630962",
      "gen_ai_detection_method": {
        "detection_method": "NONE"
      },
      "giphy_media_info": null,
      "has_audio": null,
      "has_high_risk_gen_ai_inform_treatment": null,
      "has_viewer_saved": null,
      "id": "4046965121367829379_63458233695",
      "image_versions2": {
        "candidates": []
      },
      "injected": null,
      "is_dash_eligible": null,
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 204,
      "logging_info_token": "d8f474a37ca087f4b9111212f8b1d69e",
      "media_overlay_info": null,
      "media_type": 19,
      "metaPlace": null,
      "meta_place": null,
      "number_of_qualities": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQUltY1NZZ1pBQkI0TTkzYUtJMXV2aDI0MDQ2OTY1MTIxMzY3ODI5Mzc5Iiwic2VydmVyX3Rva2VuI...",
      "original_height": 612,
      "original_lang_for_translations": null,
      "original_width": 612,
      "permalink": "https://www.threads.com/@thejohnnytodd/post/DgptVYNhmuD",
      "pk": "4046965121367829379",
      "product_type": "text_post",
      "sharing_friction_info": {
        "sharing_friction_payload": null,
        "should_have_sharing_friction": false
      }
    }
  ],
  "post": {
    "__isXDTTextAppMediaInterface": "XDTMediaDict",
    "accessibility_caption": null,
    "additional_like_count": null,
    "ai_label_info": null,
    "audience": null,
    "audio": null,
    "canonical_url": null,
    "caption": {
      "can_translate": null,
      "has_translation": null,
      "pk": "18174016393487005",
      "text": "Attention, please! \n\nThe first images from our Nancy Grace Roman Space Telescope will be released today. Watch this space! 👀🔭✨",
      "text_translation": null
    },
    "caption_add_on": null,
    "caption_is_edited": false,
    "carousel_media": null,
    "code": "DgptMiuCZ1h",
    "detected_language": "en",
    "direct_reply_count": 260,
    "fbid": "18174016390487005",
    "gen_ai_detection_method": {
      "detection_method": "NONE"
    },
    "giphy_media_info": null,
    "has_audio": null,
    "has_high_risk_gen_ai_inform_treatment": null,
    "has_viewer_saved": null,
    "id": "4046964514175425889_28829152388",
    "image_versions2": {
      "candidates": []
    },
    "injected": null,
    "is_dash_eligible": null,
    "is_fb_only": null,
    "is_internal_only": null,
    "is_paid_partnership": false,
    "like_and_view_counts_disabled": false,
    "like_count": 14027,
    "logging_info_token": null,
    "media_overlay_info": null,
    "media_type": 19,
    "metaPlace": null,
    "meta_place": null,
    "number_of_qualities": null,
    "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjpmYWxzZSwidXVpZCI6IkFxeHlWb1FfbVJDWFhvZWYzamptbkVzNDA0Njk2NDUxNDE3NTQyNTg4OSIsInNlcnZlcl90b2tlb...",
    "original_height": 612,
    "original_lang_for_translations": null,
    "original_width": 612,
    "permalink": "https://www.threads.com/@nasa/post/DgptMiuCZ1h"
  },
  "relatedPosts": [
    {
      "__isXDTTextAppMediaInterface": "XDTMediaDict",
      "accessibility_caption": null,
      "additional_like_count": null,
      "ai_label_info": null,
      "audience": null,
      "audio": null,
      "canonical_url": null,
      "caption": {
        "can_translate": null,
        "has_translation": null,
        "pk": "18034663751686102",
        "text": "Who's ready to see the first images from the Nancy Grace Roman Space Telescope this afternoon?",
        "text_translation": null
      },
      "caption_add_on": null,
      "caption_is_edited": false,
      "carousel_media": null,
      "code": "DgpwWq8GAHO",
      "detected_language": "en",
      "fbid": "18034663730686102",
      "gen_ai_detection_method": {
        "detection_method": "NONE"
      },
      "giphy_media_info": null,
      "has_audio": null,
      "has_high_risk_gen_ai_inform_treatment": null,
      "has_viewer_saved": null,
      "id": "4046978404335485390_63418347640",
      "image_versions2": {
        "candidates": []
      },
      "injected": null,
      "is_dash_eligible": null,
      "is_fb_only": null,
      "is_internal_only": null,
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 4370,
      "logging_info_token": null,
      "media_overlay_info": null,
      "media_type": 19,
      "metaPlace": null,
      "meta_place": null,
      "number_of_qualities": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQUltY1NZZ1pBQkI0TTkzYUtJMXV2aDI0MDQ2OTc4NDA0MzM1NDg1MzkwIiwic2VydmVyX3Rva2VuI...",
      "original_height": 612,
      "original_lang_for_translations": null,
      "original_width": 612,
      "permalink": "https://www.threads.com/@novapbs/post/DgpwWq8GAHO",
      "pk": "4046978404335485390"
    }
  ],
  "success": true,
  "threadItems": [
    {
      "__isXDTTextAppMediaInterface": "XDTMediaDict",
      "accessibility_caption": null,
      "additional_like_count": null,
      "ai_label_info": null,
      "audience": null,
      "audio": null,
      "canonical_url": null,
      "caption": null,
      "caption_add_on": null,
      "caption_is_edited": false,
      "carousel_media": null,
      "code": "Dgs0pFYla2m",
      "detected_language": null,
      "fbid": "17962321269017620",
      "gen_ai_detection_method": {
        "detection_method": "NONE"
      },
      "giphy_media_info": null,
      "has_audio": null,
      "has_high_risk_gen_ai_inform_treatment": null,
      "has_viewer_saved": null,
      "id": "4047841686797528486_28829152388",
      "image_versions2": {
        "candidates": []
      },
      "injected": null,
      "is_dash_eligible": null,
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 1176,
      "logging_info_token": null,
      "media_overlay_info": null,
      "media_type": 19,
      "metaPlace": null,
      "meta_place": null,
      "number_of_qualities": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjpmYWxzZSwidXVpZCI6IkFJbWNTWWdaQUJCNE05M2FLSTF1dmgyNDA0Nzg0MTY4Njc5NzUyODQ4NiIsInNlcnZlcl90b2tlb...",
      "original_height": 612,
      "original_lang_for_translations": null,
      "original_width": 612,
      "permalink": "https://www.threads.com/@nasa/post/Dgs0pFYla2m",
      "pk": "4047841686797528486",
      "product_type": "text_post",
      "sharing_friction_info": {
        "sharing_friction_payload": null,
        "should_have_sharing_friction": false
      }
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments[].caption.text` | The raw text body of the post or reply caption. |
| `comments[].like_count` | The total number of likes received by the post or comment. |
| `comments[].taken_at` | The Unix timestamp in seconds indicating when the post was published. |
| `comments[].permalink` | The direct web URL linking to the post on Threads. |
| `comments[].text_post_app_info.direct_reply_count` | The number of direct replies posted in response to this item. |
| `comments[].text_post_app_info.reply_to_author.username` | The handle of the user to whom this post or comment is replying. |
| `comments[].user.username` | The Threads handle of the user who published the post. |
| `comments[].giphy_media_info.images.fixed_height.url` | The direct URL to an attached Giphy GIF, if present. |

### Notes

- The `url` parameter must be a full Threads post URL, such as `https://www.threads.net/@nasa/post/DgptMiuCZ1h`.
- Set `cache_max_age` (e.g., `1d`) to return stored responses when fresh scraping is not required, or `trim` to true to reduce response size.
- To extract posts from an entire profile rather than a single URL, use [Threads User Posts](/apis/scrapecreators/threads-user-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/threads-post.json`](../../../catalog/models/scrapecreators/threads-post.json) · Store page: https://www.sandbase.ai/model/scrapecreators/threads-post
