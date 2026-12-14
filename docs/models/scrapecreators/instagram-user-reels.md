# ScrapeCreators Instagram User Reels API: pricing, parameters and code examples

`scrapecreators/instagram-user-reels` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Returns a paginated list of a user's public Instagram reels (short-form videos).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-user-reels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-user-reels', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-user-reels", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-user-reels", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-user-reels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `handle` | string |  | Instagram handle. Use user_id for faster response times.  |
| `max_id` | string |  | Max id to get more reels. Get 'max_id' from previous response.  |
| `user_id` | string |  | Instagram user id. Use this for faster response times.  |

## Details

This API retrieves a paginated list of public Instagram reels for a specified creator. Requests require either an Instagram handle or user ID, with user ID providing faster responses. Results return under an items array containing media objects, audio metadata, and pagination cursors.

### Use cases

- Track video publication frequency and captions from competitor Instagram accounts.
- Catalog licensed music tracks and original audio used in creator reels.
- Audit account verification status and author details associated with video posts.
- Ingest short-form video timelines into social media monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-user-reels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | No | Instagram user id. Use this for faster response times. |
| `handle` | string | No | Instagram handle. Use user_id for faster response times. |
| `max_id` | string | No | Max id to get more reels. Get 'max_id' from previous response. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "media": {
        "are_remixes_crosspostable": true,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boost_unavailable_reason_v2": [],
        "can_see_insights_as_brand": false,
        "can_viewer_reshare": true,
        "can_viewer_save": true,
        "caption": {
          "bit_flags": 0,
          "content_type": "comment",
          "created_at": 1797112614,
          "created_at_utc": 1797112614,
          "did_report_as_spam": false,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": 4050796496776169000,
          "pk": "18178242634459287",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "strong_id__": "18178242634459287",
          "text": "Night time orbit over Southeast Asia.  This timelapse is shot in the direction of space station's travel and captures the multicolored fishing boats in the o...",
          "type": 1,
          "user": {
            "fbid_v2": 17841449968892696,
            "full_name": "Anil | Astronaut Space Doctor",
            "id": "50101577629",
            "is_private": false,
            "is_unpublished": false,
            "is_verified": true,
            "pk": 50101577629,
            "pk_id": "50101577629",
            "profile_pic_id": "3892672251128843704_50101577629",
            "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/694288695_18070922726665630_4799108392660214100_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby40OTYuYzIifQ&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_cat=1&_nc_oc=Q6cZ2gFCnSpjzP1sjEvysTmdDL15XiX_C5EzNMCnxnRF4tBU-j2JBqwqx2Ngv9MPg-7xSMc&_nc_ohc=Hk1GEAM6uL0Q7kNvwF0xuQ3&_nc_gid=mTi2j11-9KrLek33R_HdcA&edm=ACHbZRIBAAAA&ccb=7-5&_nc_ct=FQQlABUALDwVAhUCAAAA&oh=00_AQWfAYoga7HLbn7jWc4JyZ4UZMY0MZxJhYjp9sl0RrovYA&oe=6B24D0CC&_nc_sid=c024bc",
            "strong_id__": "50101577629",
            "username": "astro_anil"
          },
          "user_id": 50101577629
        },
        "caption_is_edited": false,
        "client_cache_key": "NDA1MDc5NjQ5Njc3NjE2OTA4Mw==.3",
        "clips_demotion_control": {
          "confirmation_body": "We'll suggest fewer posts like this.",
          "confirmation_icon": "none",
          "confirmation_style": "bottomsheet",
          "confirmation_title": "Post hidden",
          "confirmation_title_style": "large_left",
          "enable_word_wrapping": true,
          "followup_options": [
            "..."
          ],
          "title": "Not interested",
          "title_style": "normal",
          "undo_style": "top_right"
        },
        "clips_metadata": {
          "achievements_info": {
            "num_earned_achievements": null,
            "show_achievements": false
          },
          "additional_audio_info": {
            "additional_audio_username": null,
            "audio_reattribution_info": "..."
          },
          "asset_recommendation_info": null,
          "audio_ranking_info": {},
          "audio_type": "original_sounds",
          "basel_template_info_for_ig_app": {
            "is_basel_template": null,
            "original_template_media_id": null,
            "should_show_reuse_setting_for_owner": false,
            "use_template_deeplink": null
          },
          "branded_content_tag_info": {
            "can_add_tag": false
          },
          "breaking_content_info": null,
          "breaking_creator_info": null,
          "challenge_info": null,
          "clips_creation_entry_point": "clips",
          "content_appreciation_info": {
            "enabled": false,
            "entry_point_container": null
          },
          "contextual_highlight_info": null,
          "cutout_sticker_info": [],
          "disable_use_in_clips_client_cache": false,
          "external_media_info": null,
          "featured_label": null,
          "is_fan_club_promo_video": null,
          "is_public_chat_welcome_video": false,
          "is_shared_to_fb": false
        },
        "clips_tab_pinned_user_ids": [],
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "full_name": "NASA",
            "id": "528817151",
            "is_private": false,
            "is_verified": true,
            "pk": 528817151,
            "pk_id": "528817151",
            "profile_pic_id": "1735715738009579084_528817151",
            "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_cat=1&_nc_oc=Q6cZ2gHzw2azuGpci-SNzvku-gqmHN4WpAR3Mkyajcxo00rPaePNHqVF4Vz_EpQJgG23Pws&_nc_ohc=-LVmw7FXoWAQ7kNvwE4Vqxw&_nc_gid=mTi2j11-9KrLek33R_HdcA&edm=ACHbZRIBAAAA&ccb=7-5&_nc_ct=FQQlABUALDwVAhUCAAAA&oh=00_AQWyRNDsLPrq87q9eUmipmDhAQy33mXyJ_hjdS-kRkXSew&oe=6B24E7E9&_nc_sid=c024bc",
            "strong_id__": "528817151",
            "username": "nasa"
          }
        ],
        "code": "Dg3UfOnvYZ7",
        "collaborator_edit_eligibility": false,
        "comment_count": 851,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "created_at": "2026-12-12T21:57:29.000Z"
      }
    }
  ],
  "paging_info": {
    "max_id": "sc:eyJ2ZXJzaW9uIjoxLCJlbmRwb2ludCI6InJlZWxzIiwiaGFuZGxlIjoibmFzYSIsInVzZXJJZCI6IjUyODgxNzE1MSIsInJlZWxzVGFiVXNlcklkIjoiMTc4NDE0MDE0NzQ1MzgyNjIiLCJjdXJzb3IiOi...",
    "more_available": true
  },
  "status": "ok",
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[].media.caption.text` | The plain text caption accompanying the reel. |
| `items[].media.caption.created_at_utc` | The UTC creation timestamp of the post caption, expressed in Unix seconds. |
| `items[].media.caption.user.username` | The Instagram handle of the user who published or owns the post. |
| `items[].media.caption.user.is_verified` | Boolean indicating whether the post creator has a verified Instagram account badge. |
| `items[].media.clips_metadata.audio_type` | The category of audio used in the reel, such as original_sounds. |
| `items[].media.clips_metadata.original_sound_info.duration_in_ms` | The total length of the audio track in milliseconds. |
| `items[].media.clips_metadata.original_sound_info.audio_parts[].display_artist` | The artist name credited on licensed music tracks used in the reel. |
| `items[].media.clips_metadata.original_sound_info.audio_parts[].display_title` | The song title for licensed audio embedded within the reel. |

### Notes

- Provide either `handle` or `user_id`; supplying `user_id` yields faster response times.
- Paginate through results by taking the `max_id` from a response and passing it as the `max_id` query parameter in the subsequent request.
- Set `trim` to `true` to omit extended nested metadata and reduce the overall response payload size.
- To fetch standard timeline images and carousel posts instead of short-form reels, use [scrapecreators/instagram-user-posts](/apis/scrapecreators/instagram-user-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-user-reels.json`](../../../catalog/models/scrapecreators/instagram-user-reels.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-user-reels
