# ScrapeCreators Threads User Posts API: pricing, parameters and code examples

`scrapecreators/threads-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches the most recent posts from a Threads user, returning id, caption text, code, like_count, reshare_count, direct_reply_count, repost_count, image_versions2, video_versions, and taken_at.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/threads-user-posts", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/threads-user-posts', {'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/threads-user-posts", {
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/threads-user-posts", sandbase.Params{
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/threads-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `handle` | string | yes | Threads username.  |

## Details

A list under posts, one row per item. The response also carries success. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches the most recent posts from a Threads user, returning id, caption text, code, like_count, reshare_count, direct_reply_count, repost_count, image_versions2, video_versions, and taken_at. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/threads-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Threads username. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "accessibility_caption": null,
      "audio": null,
      "caption": {
        "has_translation": null,
        "pk": "18174016393487005",
        "text": "Attention, please! \n\nThe first images from our Nancy Grace Roman Space Telescope will be released today. Watch this space! 👀🔭✨"
      },
      "caption_add_on": null,
      "caption_is_edited": false,
      "carousel_media": null,
      "code": "DgptMiuCZ1h",
      "gen_ai_detection_method": {
        "detection_method": "NONE"
      },
      "giphy_media_info": null,
      "has_audio": null,
      "id": "4046964514175425889_28829152388",
      "image_versions2": {
        "candidates": []
      },
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 14024,
      "logging_info_token": null,
      "media_overlay_info": null,
      "media_type": 19,
      "metaPlace": null,
      "meta_place": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjpmYWxzZSwidXVpZCI6IkFJS3d0TmRpbkpUMGRYZkJPaVV1djloNDA0Njk2NDUxNDE3NTQyNTg4OSIsInNlcnZlcl90b2tlb...",
      "original_height": 612,
      "original_width": 612,
      "pk": "4046964514175425889",
      "sharing_friction_info": {
        "sharing_friction_payload": null,
        "should_have_sharing_friction": false
      },
      "taken_at": 1796655786,
      "text_post_app_info": {
        "custom_feed_preview_info": null,
        "direct_reply_count": 260,
        "hush_info": null,
        "is_markup": false,
        "is_post_unavailable": false,
        "is_reply": false,
        "link_preview_attachment": null,
        "linked_inline_media": null,
        "pinned_post_info": {
          "is_pinned_to_parent_post": false,
          "is_pinned_to_profile": true
        },
        "post_unavailable_reason": null,
        "private_reply_partner": null,
        "quote_count": 49,
        "related_trends_info": null,
        "reply_control": "everyone",
        "reply_to_author": null,
        "repost_count": 370,
        "reshare_count": 80,
        "root_post_author": null,
        "self_thread_count": 0,
        "share_info": {
          "quoted_attachment_author_attribution_allowed": true,
          "quoted_attachment_post": null,
          "quoted_attachment_post_unavailable": false,
          "quoted_post": null,
          "reposted_post": null
        },
        "show_header_follow": false,
        "special_effects_enabled_str": "",
        "tag_header": null,
        "text_fragments": {
          "fragments": [
            {
              "fragment_type": "plaintext",
              "link_fragment": null,
              "linkified_web_url": null,
              "mention_fragment": null,
              "plaintext": "Attention, please! \n\nThe first images from our Nancy Grace Roman Space Telescope will be released today. Watch this space! 👀🔭✨",
              "tag_fragment": null
            }
          ]
        }
      },
      "transcription_data": null,
      "url": "https://www.threads.com/@nasa/post/DgptMiuCZ1h",
      "user": {
        "friendship_status": null,
        "has_onboarded_to_text_post_app": true,
        "id": "28829152388",
        "is_verified": true,
        "pk": "28829152388",
        "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/v/t51.82787-19/669747085_18089786557960389_922072622069351626_n.jpg?stp=dst-jpg_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI...",
        "text_post_app_is_private": false,
        "transparency_label": null,
        "transparency_product": null,
        "transparency_product_enabled": false,
        "username": "nasa"
      },
      "video_versions": null
    }
  ],
  "success": true
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/threads-user-posts.json`](../../../catalog/models/scrapecreators/threads-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/threads-user-posts
