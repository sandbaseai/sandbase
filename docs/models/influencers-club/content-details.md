# Influencers.club Content Details API: pricing, parameters and code examples

`influencers-club/content-details` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** sync

Post Details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.04)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/content-details", "platform": "instagram", "post_id": "4017953995096374853"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/content-details', {'platform': 'instagram', 'post_id': '4017953995096374853'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/content-details", {
  "platform": "instagram",
  "post_id": "4017953995096374853"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/content-details", sandbase.Params{
	"platform": "instagram",
	"post_id": "4017953995096374853",
})
```

Same call via the path form: `POST /v1/api/influencers-club/content-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | post id  |
| `platform` | string | yes | Platform.  |
| `content_type` | string |  | What to return for the post: data (default; post stats, author, caption), comments, transcript (video or Reels), or audio (Instagram Reels and TikTok).  |
| `pagination_token` | string |  | pagination token  |

## Details

The Influencers.club Content Details API returns detailed metadata for a specific social media post, including author details, metrics, media assets, and text content. Requests require the target platform and post ID, with optional parameters to select specific content types like comments, transcripts, or audio.

### Use cases

- Retrieve engagement metrics such as like counts and comment counts for a specific social post.
- Extract post captions, hashtags, and user mentions for content analysis.
- Fetch hosted image and video URLs alongside their original resolution dimensions.
- Verify post author account information, including verification status and profile image assets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/content-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "post_id": "4017953995096374853"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | Platform. |
| `content_type` | string | No | What to return for the post: data (default; post stats, author, caption), comments, transcript (video or Reels), or audio (Instagram Reels and TikTok). |
| `post_id` | string | Yes | post id |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "accessibility_caption": null,
    "ai_label_info": null,
    "caption": {
      "created_at": 1793197471,
      "created_at_utc": 1793197471,
      "did_report_as_spam": false,
      "hashtags": [
        "#Nebula"
      ],
      "id": "4017953995096374853",
      "is_covered": false,
      "is_ranked_comment": false,
      "mentions": [
        "@NASAWebb"
      ],
      "pk": "18102932486642597",
      "private_reply_status": 0,
      "share_enabled": false,
      "text": "Fire burn and cauldron bubble 🫧\n\nThe @NASAWebb telescope spotted stars brewing in this cosmic site of toil and trouble. This region, named N159, is 161,000 l...",
      "type": 1
    },
    "caption_is_edited": false,
    "carousel_media": null,
    "carousel_media_count": null,
    "clips_metadata": null,
    "coauthor_producers": [],
    "code": "DfCo97ZlL5F",
    "comments_disabled": null,
    "has_audio": null,
    "id": "4017953995096374853",
    "image_versions": {
      "items": [
        {
          "height": 1080,
          "is_spatial_image": false,
          "url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEToBjffBCpfiuYLijnfihaLiCpEBQ1wBG6tiCBLOG6hiQlHiQvLiG1wBhltiC...",
          "url_original": "https://scontent-arn2-1.cdninstagram.com/v/t51.82787-15/870167702_18663198346049152_3666677082777600970_n.jpg?stp=dst-jpg_e35_s1080x1080_sh2.08_tt6&_nc_cat=1...",
          "width": 1080
        }
      ]
    },
    "invited_coauthor_producers": [],
    "is_paid_partnership": false,
    "is_video": false,
    "like_and_view_counts_disabled": false,
    "location": null,
    "locations": [],
    "media_attributions_data": [],
    "media_name": "post",
    "media_overlay_info": null,
    "media_type": 1,
    "metrics": {
      "comment_count": 881,
      "fb_comment_count": null,
      "fb_like_count": null,
      "fb_play_count": null,
      "ig_comment_count": 881,
      "ig_like_count": 215854,
      "ig_play_count": null,
      "like_count": 215854,
      "play_count": null,
      "repost_count": null,
      "save_count": null,
      "share_count": null,
      "user_follower_count": null,
      "user_media_count": null,
      "view_count": null
    },
    "music_metadata": {
      "audio_canonical_id": null,
      "audio_type": null,
      "music_info": null,
      "original_sound_info": null,
      "pinned_media_ids": null
    },
    "original_height": 1365,
    "original_width": 1365,
    "pk": "4017953995096374853",
    "preview_comments": [],
    "product_type": "feed",
    "sharing_friction_info": {
      "bloks_app_url": null,
      "sharing_friction_payload": null,
      "should_have_sharing_friction": false
    },
    "sponsor_tags": [],
    "tagged_users": [],
    "taken_at": 1793197470,
    "taken_at_date": "2026-10-28T14:24:30+00:00",
    "taken_at_ts": 1793197470,
    "tappable_elements": [],
    "thumbnail_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEToBjffBCpfiuYLijnfihaLiCpEBQ1wBG6tiCBLOG6hiQlHiQvLiG1wBhltiC...",
    "user": {
      "account_badges": [],
      "account_type": 2,
      "aigm_account_label_info": {
        "is_auto_detected": false,
        "is_enabled": false,
        "is_manually_enabled": false
      },
      "can_see_quiet_post_attribution": true,
      "eligible_for_text_app_activation_badge": false,
      "fan_club_info": {
        "autosave_to_exclusive_highlight": null,
        "connected_member_count": null,
        "fan_club_id": null,
        "fan_club_name": null,
        "fan_consideration_page_revamp_eligiblity": null,
        "has_created_ssc": null,
        "has_enough_subscribers_for_ssc": null,
        "is_fan_club_gifting_eligible": null,
        "is_fan_club_referral_eligible": null,
        "is_free_trial_eligible": null,
        "largest_public_bc_id": null,
        "should_show_playlists_in_profile_tab": null,
        "subscriber_count": null
      },
      "fbid_v2": "17841401474538262",
      "feed_post_reshare_disabled": false,
      "full_name": "NASA",
      "has_anonymous_profile_picture": false,
      "id": "528817151",
      "is_active_on_text_post_app": true,
      "is_favorite": false,
      "is_private": false,
      "is_ring_creator": false,
      "is_unpublished": false,
      "is_verified": true,
      "latest_reel_media": 0,
      "profile_pic_id": "1735715738009579084",
      "profile_pic_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEToBjfuOQ6omG8KmhSKBQvHBQlt4h8oOGSEBG8fOQ8LBQ8uignLBGcuBQlfBG...",
      "profile_pic_url_original": "https://scontent-arn2-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_key=...",
      "show_account_transparency_details": true,
      "show_ring_award": false,
      "text_post_app_is_private": false,
      "third_party_downloads_enabled": 2,
      "transparency_product_enabled": false,
      "user_activation_info": {},
      "username": "nasa"
    },
    "video_duration": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.id` | The unique identifier of the social media post as a string. |
| `result.caption.text` | The full text caption associated with the post, including emojis and line breaks. |
| `result.caption.hashtags[]` | A list of hashtag strings extracted directly from the post caption. |
| `result.caption.mentions[]` | A list of user account handle strings mentioned in the post caption. |
| `result.metrics.like_count` | The total number of likes recorded for the post. |
| `result.metrics.comment_count` | The total number of comments received on the post. |
| `result.image_versions.items[].url` | The direct web URL to a sized version of the post image asset. |
| `result.taken_at_date` | The ISO 8601 timestamp representing when the post was originally published. |
| `result.user.username` | The platform handle of the creator who published the post. |
| `result.user.is_verified` | Boolean indicator showing whether the creator account has verified status. |

### Notes

- Use the content_type parameter to toggle between standard post data, comments, audio, or video transcripts.
- Pagination is explicit; use the pagination_token field to request subsequent pages when paginating comments or related collections.
- Optional fields such as video_url, carousel_media, or location may return null depending on the media type and platform availability.
- To retrieve a creator's historical post IDs before requesting individual details, use [influencers-club/content-posts](/apis/influencers-club/content-posts).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.04 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/content-details.json`](../../../catalog/models/influencers-club/content-details.json) · Store page: https://www.sandbase.ai/model/influencers-club/content-details
