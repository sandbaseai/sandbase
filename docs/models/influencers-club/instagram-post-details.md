# Influencers.club Instagram Post Details API: pricing, parameters and code examples

`influencers-club/instagram-post-details` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.032 per call · **Modes:** sync

Post Details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.032)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/instagram-post-details", "url": "https://www.instagram.com/p/DgqSvVqn29N/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/instagram-post-details', {'url': 'https://www.instagram.com/p/DgqSvVqn29N/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/instagram-post-details", {
  "url": "https://www.instagram.com/p/DgqSvVqn29N/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/instagram-post-details", sandbase.Params{
	"url": "https://www.instagram.com/p/DgqSvVqn29N/",
})
```

Same call via the path form: `POST /v1/api/influencers-club/instagram-post-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram post or reel URL, such as https://www.instagram.com/p/DfdAEEIA6oP/. Short links are unsupported.  |
| `content_type` | string |  | What to return for the post: data (default; post stats, author, caption), comments, transcript (Reels or video), or audio (Reels).  |
| `pagination_token` | string |  | pagination token  |

## Details

This API retrieves metadata, media details, and engagement assets for a specific Instagram post or Reel using its canonical URL. Depending on the requested content type, it returns post metadata, comments, transcripts, or audio tracks. It delivers a direct JSON response without automatic enrichment or follow-up calls.

### Use cases

- Extract full-resolution image and video URLs from multi-slide carousel posts.
- Identify tagged accounts, their coordinates, and user verification statuses within an image.
- Retrieve post captions, mentions, and publishing timestamps for content auditing.
- Fetch comments or Reels transcripts by specifying the desired content type.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/instagram-post-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/p/DgqSvVqn29N/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram post or reel URL, such as https://www.instagram.com/p/DfdAEEIA6oP/. Short links are unsupported. |
| `content_type` | string | No | What to return for the post: data (default; post stats, author, caption), comments, transcript (Reels or video), or audio (Reels). |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "accessibility_caption": null,
    "ai_label_info": null,
    "caption": {
      "created_at": 1796675473,
      "created_at_utc": 1796675473,
      "did_report_as_spam": false,
      "hashtags": [],
      "id": "4047129633062088525",
      "is_covered": false,
      "is_ranked_comment": false,
      "mentions": [
        "@NASARoman"
      ],
      "pk": "18088822379702031",
      "private_reply_status": 0,
      "share_enabled": false,
      "text": "The Nancy Grace Roman Space Telescope’s first images are here! Scroll through to see these seven breathtaking images, starting with the Carina Nebula Complex...",
      "type": 1
    },
    "caption_is_edited": false,
    "carousel_media": [
      {
        "accessibility_caption": null,
        "carousel_parent_id": "4047129633062088525_528817151",
        "id": "4047108283276563394",
        "image_versions": {
          "items": [
            {
              "height": 1358,
              "is_spatial_image": false,
              "url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEThOjfhBQ6HOdYtmhvuihTEiGSoBonLOQlEiCSKBhBHihaYOG8oBxnfiGTYBG...",
              "url_original": "https://scontent-arn2-1.cdninstagram.com/v/t39.30808-6/927475253_18676293307049152_8544148393293636411_n.jpg?stp=dst-jpg_e35_p1080x1080_q90_sh2.08_tt6&_nc_ca...",
              "width": 1080
            }
          ]
        },
        "is_video": false,
        "location": null,
        "media_name": "album_item",
        "media_overlay_info": null,
        "media_type": 1,
        "original_height": 1350,
        "original_width": 1074,
        "pk": "4047108283276563394",
        "product_type": "carousel_item",
        "sharing_friction_info": {
          "bloks_app_url": null,
          "sharing_friction_payload": null,
          "should_have_sharing_friction": false
        },
        "sponsor_tags": [],
        "tagged_users": [
          {
            "position": [
              0.5
            ],
            "show_category_of_user": false,
            "user": {
              "full_name": "NASA Goddard",
              "id": "3808579",
              "is_private": false,
              "is_verified": true,
              "profile_pic_id": "2713502617231003089",
              "profile_pic_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEToBjfuOQ6omG8KmhSoOGTuiGvEOJnYihlhOQpYOGlhiClHBClf4hBYih8fOQ...",
              "profile_pic_url_original": "https://scontent-arn2-1.cdninstagram.com/v/t51.2885-19/259425979_4763874963660268_347188873176140064_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=103&_nc_map=ur...",
              "username": "nasagoddard"
            },
            "x": 0.5,
            "y": 0.5
          }
        ],
        "taken_at": 1796675469,
        "taken_at_date": "2026-12-07T20:31:09+00:00",
        "taken_at_ts": 1796675469,
        "tappable_elements": [],
        "thumbnail_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEThOjfhBQ6HOdYtmhvuihTEiGSoBonLOQlEiCSKBhBHihaYOG8oBxnfiGTYBG...",
        "video_url": null
      }
    ],
    "carousel_media_count": 7,
    "clips_metadata": null,
    "coauthor_producers": [
      {
        "full_name": "The White House",
        "id": "72012334051",
        "is_private": false,
        "is_verified": true,
        "pk": "72012334051",
        "profile_pic_id": "3912267415128497390",
        "profile_pic_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEToBjffBCpfiuYLOjnEBGlLOGahOQ2wBGpKBGcHOG6YiC8YBQlHiG1wiC6YBQ...",
        "profile_pic_url_original": "https://scontent-arn2-1.cdninstagram.com/v/t51.82787-19/716190380_17915098461406052_6840388416652415739_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_...",
        "username": "whitehouse"
      }
    ],
    "code": "DgqSvVqn29N",
    "comments_disabled": null,
    "has_audio": null,
    "id": "4047129633062088525",
    "image_versions": {
      "items": [
        {
          "height": 1358,
          "is_spatial_image": false,
          "url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEThOjfhBQ6HOdYtmhvuihTEiGSoBonLOQlEiCSKBhBHihaYOG8oBxnfiGTYBG...",
          "url_original": "https://scontent-arn2-1.cdninstagram.com/v/t39.30808-6/927475253_18676293307049152_8544148393293636411_n.jpg?stp=dst-jpg_e35_p1080x1080_q90_sh2.08_tt6&_nc_ca...",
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
    "media_name": "album",
    "media_overlay_info": null,
    "media_type": 8,
    "metrics": {
      "comment_count": 6335,
      "fb_comment_count": null,
      "fb_like_count": null,
      "fb_play_count": null,
      "ig_comment_count": 6335,
      "ig_like_count": 1364619,
      "ig_play_count": null,
      "like_count": 1364619,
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
    "original_height": 1350,
    "original_width": 1074,
    "pk": "4047129633062088525",
    "preview_comments": [],
    "product_type": "carousel_container",
    "sharing_friction_info": {
      "bloks_app_url": null,
      "sharing_friction_payload": null,
      "should_have_sharing_friction": false
    },
    "sponsor_tags": [],
    "tagged_users": [
      {
        "position": [
          0.5
        ],
        "show_category_of_user": false,
        "user": {
          "full_name": "NASA Goddard",
          "id": "3808579",
          "is_private": false,
          "is_verified": true,
          "profile_pic_id": "2713502617231003089",
          "profile_pic_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEToBjfuOQ6omG8KmhSoOGTuiGvEOJnYihlhOQpYOGlhiClHBClf4hBYih8fOQ...",
          "profile_pic_url_original": "https://scontent-arn2-1.cdninstagram.com/v/t51.2885-19/259425979_4763874963660268_347188873176140064_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=103&_nc_map=ur...",
          "username": "nasagoddard"
        },
        "x": 0.5,
        "y": 0.5
      }
    ],
    "taken_at": 1796675470,
    "taken_at_date": "2026-12-07T20:31:10+00:00",
    "taken_at_ts": 1796675470,
    "tappable_elements": [],
    "thumbnail_url": "https://ig.socialapi-v2.workers.dev/?q=Zk3YpkB9murhltrR5XJR5doVp0fumG8Rlt3RZyKh5Xgep0gMm0i-zjrtmEThOjfhBQ6HOdYtmhvuihTEiGSoBonLOQlEiCSKBhBHihaYOG8oBxnfiGTYBG...",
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
| `result.caption.text` | The full text content of the post caption. |
| `result.caption.mentions[]` | A list of Instagram account handles mentioned directly within the post caption. |
| `result.caption.created_at_utc` | The timestamp when the caption was published, formatted as a Unix epoch integer. |
| `result.carousel_media[].id` | The unique numeric identifier string for an individual slide within a carousel post. |
| `result.carousel_media[].image_versions.items[].url` | The hosted image file URL at a specific resolution. |
| `result.carousel_media[].image_versions.items[].width` | The horizontal pixel width of the media asset. |
| `result.carousel_media[].is_video` | A boolean indicating whether the specific carousel item is a video rather than a static image. |
| `result.carousel_media[].tagged_users[].user.username` | The Instagram handle of an account tagged directly in the media slide. |
| `result.carousel_media[].tagged_users[].position[]` | The normalized horizontal and vertical coordinates representing where the tag is placed on the media. |
| `result.carousel_media[].taken_at_date` | The media creation timestamp in ISO 8601 UTC format. |

### Notes

- The `url` parameter requires a full canonical Instagram post or Reel link (such as `https://www.instagram.com/p/DgqSvVqn29N/`); shortened URLs are not supported.
- Set `content_type` to `data` (default), `comments`, `transcript`, or `audio` to change the returned data structure.
- Pagination is explicit using `pagination_token`; results return empty when no data is found or tokens expire.
- To discover post URLs from a specific profile before requesting details, query [influencers-club/instagram-creator-posts](/apis/influencers-club/instagram-creator-posts).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.032 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/instagram-post-details.json`](../../../catalog/models/influencers-club/instagram-post-details.json) · Store page: https://www.sandbase.ai/model/influencers-club/instagram-post-details
