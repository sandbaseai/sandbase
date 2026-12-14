# ScrapeCreators Threads Search Posts API: pricing, parameters and code examples

`scrapecreators/threads-search-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count, reshare_count, direct_reply_count, user info, and image_versions2.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/threads-search-posts", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/threads-search-posts', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/threads-search-posts", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/threads-search-posts", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/threads-search-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `query` | string | yes | Keyword to search for.  |

## Details

A list under posts, one row per item. The response also carries success. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count, reshare_count, direct_reply_count, user info, and image_versions2. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/threads-search-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword to search for. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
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
        "pk": "18120438379821765",
        "text": "#coffee",
        "text_translation": null
      },
      "caption_add_on": null,
      "caption_is_edited": false,
      "carousel_media": null,
      "code": "DgYMHWNlJIj",
      "detected_language": "en",
      "fbid": "18120438376821765",
      "gen_ai_detection_method": {
        "detection_method": "NONE"
      },
      "giphy_media_info": null,
      "has_audio": true,
      "has_high_risk_gen_ai_inform_treatment": null,
      "has_viewer_saved": null,
      "id": "4042033947009651235_66796198428",
      "image_versions2": {
        "candidates": [
          {
            "height": 1136,
            "url": "https://scontent-phl2-1.cdninstagram.com/v/t51.71878-15/935255502_1643518057515156_6749424816894008935_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=104&_nc_map=urlgen_b...",
            "width": 640
          }
        ]
      },
      "injected": null,
      "is_dash_eligible": 1,
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 7,
      "logging_info_token": "GCBjN2ZkNjQ0ZTc5ZTU0MWZmOTk5MjYzOGYxZmFmMTJhMVgTNDA0MjAzMzk0NzAwOTY1MTIzNSgDdmNuAA==",
      "media_overlay_info": null,
      "media_type": 2,
      "metaPlace": null,
      "meta_place": null,
      "number_of_qualities": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjpmYWxzZSwidXVpZCI6IkF2cGV1ZmZiVFN6SE1wM0hKbUF3ME9nNDA0MjAzMzk0NzAwOTY1MTIzNSIsInNlcnZlcl90b2tlb...",
      "original_height": 1280,
      "original_lang_for_translations": null,
      "original_width": 720,
      "permalink": "https://www.threads.com/@parekhrb1622/post/DgYMHWNlJIj",
      "pk": "4042033947009651235",
      "product_type": "feed",
      "sharing_friction_info": {
        "sharing_friction_payload": null,
        "should_have_sharing_friction": false
      },
      "source_type": null,
      "taken_at": 1796068018,
      "text_app_glimmer_post_info": null,
      "text_app_music_info": null,
      "text_post_app_info": {
        "algo_tweaks_info": null,
        "ama_info": null,
        "attachment_tombstone_info": null,
        "author_context_pill": null,
        "best_of_threads_attachment_info": null,
        "buddy_application_form_info": null,
        "buddy_application_form_reply_info": null,
        "can_reply": false,
        "chat_quote_attachment_info": null,
        "community_badge": null,
        "community_champion_card_attachment_info": null,
        "community_emoji_update_attachment_info": null,
        "community_entity_card_info": null,
        "community_founding_member_card_attachment_info": null,
        "community_voting_progress_attachment_info": null,
        "custom_feed_preview_info": null,
        "direct_reply_count": 0,
        "game_score_share_info": null,
        "gen_ai_reply_bot_on_media_deny_reason": "UNAVAILABLE",
        "ghost_post_approximate_like_count_str": null,
        "ghost_post_approximate_reply_count_str": null,
        "ghost_post_exp_time_ms": null,
        "ghost_post_reply_type": null,
        "hush_info": null,
        "id": "XDTTextPostAppMediaInfo:18120438376821765",
        "is_ghost_post": null,
        "is_liked_by_root_author": null,
        "is_markup": null,
        "is_pinched": null,
        "is_post_unavailable": false,
        "is_reply": false,
        "is_spoiler_media": null,
        "link_preview_attachment": null,
        "link_preview_response": null,
        "linked_inline_media": null,
        "pinned_post_info": null,
        "platform_podcast_episode_info": null,
        "platform_podcast_info": null,
        "post_tombstone_info": null,
        "post_unavailable_reason": null,
        "private_reply_partner": null,
        "profile_update_attachment_info": null,
        "prompt_card_attachment_info": null,
        "public_view_count_card_attachment_info": null,
        "quote_count": 0,
        "related_trends_info": null,
        "reply_approval_info": null,
        "reply_control": "everyone",
        "reply_to_author": null,
        "reply_to_post_id": null,
        "repost_count": 0,
        "reshare_count": null,
        "root_post_author": null,
        "scorecard_attachment_info": null,
        "search_trend_info_from_link_preview": null,
        "self_thread_count": null,
        "self_thread_info": null,
        "share_info": {
          "can_quote_attachment": "author_limited_quote",
          "quoted_attachment_author_attribution_allowed": true,
          "quoted_attachment_post": null,
          "quoted_attachment_post_unavailable": false,
          "quoted_post": null,
          "reposted_post": null
        },
        "shareable_metric_card_attachment_info": null,
        "show_header_follow": null,
        "snippet_attachment_info": null,
        "special_effects_enabled_str": "",
        "sport_team_allegiance_card_attachment_info": null,
        "stitched_attachment_info": null,
        "system_status_message": null,
        "tag_header": null,
        "tappable_elements": null,
        "text_fragments": {
          "fragments": [
            {
              "cashtag_fragment": null,
              "fragment_type": "plaintext",
              "inline_sticker_fragment": null,
              "link_fragment": null,
              "linkified_in_app_url": null,
              "linkified_web_url": null,
              "looking_for_recs_fragment": null,
              "math_fragment": null,
              "mention_fragment": null,
              "plaintext": "#coffee",
              "styling_info": null
            }
          ]
        },
        "ultra_carousel_card_type": null
      },
      "transcription_data": null,
      "triage_comments": null,
      "url": "https://www.threads.com/@parekhrb1622/post/DgYMHWNlJIj",
      "user": {
        "friendship_status": null,
        "full_name": "Rupaa Parekh",
        "has_onboarded_to_text_post_app": true,
        "hd_profile_pic_versions": null,
        "id": "66796198428",
        "interop_messaging_user_fbid": "17889974781230429",
        "is_meta_ai_bot": false,
        "is_verified": false,
        "pk": "66796198428",
        "profile_pic_url": "https://scontent-phl2-1.cdninstagram.com/v/t51.2885-19/573323465_1219825463302212_7278921664109726296_n.png?stp=dst-jpg_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6...",
        "text_post_app_is_private": false,
        "transparency_label": null,
        "transparency_product": null,
        "transparency_product_enabled": false,
        "username": "parekhrb1622"
      },
      "usertags": null,
      "video_dash_manifest": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<MPD xmlns=\"urn:mpeg:dash:schema:mpd:2011\" xmlns:xsi=\"http://www.w3.org/2001/XMLSchema-instance\" xsi:schemaLocation=\"u...",
      "video_versions": [
        {
          "__typename": "XDTVideoVersion",
          "height": 1280,
          "type": 101,
          "url": "https://scontent-phl2-1.cdninstagram.com/o1/v/t2/f2/m86/AQPJjWSEOiCOZRngV_47tUEVH2N0NdQGD32C4hC2f_It3uiPwbYc1kKyoantzbdUhJhHN73KdmUTz0pFZBaVHxkznCUoYIifhIJQE...",
          "width": 720
        }
      ]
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
Machine-readable: [`catalog/models/scrapecreators/threads-search-posts.json`](../../../catalog/models/scrapecreators/threads-search-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/threads-search-posts
