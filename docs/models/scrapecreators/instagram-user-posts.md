# ScrapeCreators Instagram User Posts API: pricing, parameters and code examples

`scrapecreators/instagram-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-user-posts", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-user-posts', {'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-user-posts", {
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-user-posts", sandbase.Params{
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `handle` | string | yes | Instagram handle.  |
| `next_max_id` | string |  | Cursor to get next page of results.  |

## Details

This API returns a paginated list of public Instagram posts published by a target profile, including photos, videos, and multi-slide carousels. It requires an Instagram account handle and accepts pagination cursors alongside an optional flag to trim response payloads.

### Use cases

- Archiving media assets, captions, and publication timestamps for public creator accounts.
- Tracking post engagement trends and comment counts over time.
- Extracting tagged accounts and co-authors across brand collaboration posts.
- Monitoring new content releases from competing social media profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Instagram handle. |
| `next_max_id` | string | No | Cursor to get next page of results. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "__typename": "XDTMediaDict",
      "accessibility_caption": null,
      "ai_label_info": {
        "attribution_label_text": null
      },
      "caption": {
        "bit_flags": 0,
        "content_type": "comment",
        "created_at": 1796675473,
        "created_at_utc": 1796675473,
        "did_report_as_spam": false,
        "has_translation": null,
        "is_covered": false,
        "is_ranked_comment": false,
        "media_id": "4047129633062088525",
        "pk": "18088822379702031",
        "private_reply_status": 0,
        "share_enabled": false,
        "status": "Active",
        "strong_id__": "18088822379702031",
        "text": "The Nancy Grace Roman Space Telescope’s first images are here! Scroll through to see these seven breathtaking images, starting with the Carina Nebula Complex...",
        "type": 1,
        "user": {
          "fbid_v2": "17841401474538262",
          "full_name": "NASA",
          "id": "528817151",
          "is_private": false,
          "is_verified": true,
          "profile_pic_id": "1735715738009579084_528817151",
          "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_key=...",
          "strong_id__": "528817151",
          "username": "nasa"
        }
      },
      "caption_is_edited": false,
      "carousel_media": [
        {
          "__typename": "XDTMediaDict",
          "accessibility_caption": null,
          "carousel_parent_id": "4047129633062088525_528817151",
          "code": "DgqN4qIPZPC",
          "display_uri": "https://scontent-lga3-3.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
          "has_audio": null,
          "id": "POLARIS_4047108283276563394",
          "image_versions2": {
            "candidates": [
              {
                "height": 1350,
                "url": "https://scontent-lga3-3.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_bucketless&ig_cache_key=NDA0NzEwODI4MzI3NjU2MzM5NA%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IkNBUk9VU0VMX0lURU0ueHBpZHIuMTA3NC5zZHIucmVndWxhcl9waG90by5DMy5BcCJ9&_nc_ohc=Y8ifymRuFxkQ7kNvwGY6aKx&_nc_oc=AdpB4W1fSVYgoc3J5v5ZMZZMovQMWFJT91VDAfCfiVnWFQSD6IK1tVwRE1lG7XiNkd8&_nc_ad=z-m&_nc_cid=0&_nc_zt=23&se=8&_nc_ht=scontent-lga3-3.cdninstagram.com&_nc_gid=E2Hb9vY6Rvzc_cd_b_yueA&_nc_ss=7239b&_nc_ct=FQQlFBUKLDwVCBUCJQQAAAA&oh=00_AQXSYOt4_niUzBxoyHHdvA83vcFfYYFhiG0ULRrsyrF2SQ&oe=6B24F0B8",
                "width": 1074
              }
            ]
          },
          "media_type": 1,
          "number_of_qualities": null,
          "original_height": 1350,
          "original_width": 1074,
          "pk": "4047108283276563394",
          "strong_id__": "4047108283276563394_528817151",
          "taken_at": 1796675469,
          "usertags": {
            "in": [
              {
                "position": "...",
                "user": "..."
              }
            ]
          },
          "video_dash_manifest": null,
          "video_versions": null
        }
      ],
      "carousel_media_count": 7,
      "clips_metadata": null,
      "coauthor_producers": [
        {
          "__typename": "XDTUserDict",
          "full_name": "The White House",
          "is_verified": true,
          "pk": "72012334051",
          "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.82787-19/716190380_17915098461406052_6840388416652415739_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_...",
          "username": "whitehouse"
        }
      ],
      "code": "DgqSvVqn29N",
      "comment_count": 6236,
      "created_at": "2026-12-07T20:31:10.000Z",
      "display_uri": "https://scontent-lga3-3.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
      "has_audio": null,
      "id": "4047129633062088525_528817151",
      "ig_play_count": null,
      "image_versions2": {
        "additional_candidates": null,
        "candidates": [
          {
            "height": 1350,
            "url": "https://scontent-lga3-3.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
            "width": 1074
          }
        ],
        "scrubber_spritesheet_info_candidates": null
      },
      "is_dash_eligible": null,
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 1333398,
      "location": null,
      "media_type": 8,
      "music_metadata": {
        "music_info": null,
        "original_sound_info": null
      },
      "number_of_qualities": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiNjU5NDQzYjQtNDIzMi00MjIwLTkwZGQtNWY1YmJmMWM5ZDUxNDA0NzEyOTYzMzA2MjA4ODUyNSJ9L...",
      "original_height": 1350,
      "original_width": 1074,
      "owner": {
        "__typename": "XDTUserDict",
        "account_type": 2,
        "fan_club_info": {
          "autosave_to_exclusive_highlight": null,
          "connected_member_count": null,
          "fan_club_id": null,
          "fan_club_name": null,
          "fan_consideration_page_revamp_eligiblity": null,
          "has_enough_subscribers_for_ssc": null,
          "is_fan_club_gifting_eligible": null,
          "is_fan_club_referral_eligible": null,
          "subscriber_count": null
        },
        "fbid_v2": "17841401474538262",
        "feed_post_reshare_disabled": false,
        "full_name": "NASA",
        "has_anonymous_profile_picture": false,
        "id": "528817151",
        "is_private": false,
        "is_unpublished": false,
        "is_verified": true,
        "pk": "528817151",
        "profile_pic_id": "1735715738009579084_528817151",
        "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_key=...",
        "show_account_transparency_details": true,
        "strong_id__": "528817151",
        "third_party_downloads_enabled": 2,
        "transparency_product_enabled": false,
        "username": "nasa"
      },
      "pk": "4047129633062088525",
      "play_count": null,
      "product_type": "carousel_container",
      "strong_id__": "4047129633062088525_528817151",
      "taken_at": 1796675470,
      "url": "https://www.instagram.com/p/DgqSvVqn29N/",
      "user": {
        "__typename": "XDTUserDict",
        "account_type": 2,
        "fan_club_info": {
          "autosave_to_exclusive_highlight": null,
          "connected_member_count": null,
          "fan_club_id": null,
          "fan_club_name": null,
          "fan_consideration_page_revamp_eligiblity": null,
          "has_enough_subscribers_for_ssc": null,
          "is_fan_club_gifting_eligible": null,
          "is_fan_club_referral_eligible": null,
          "subscriber_count": null
        },
        "fbid_v2": "17841401474538262",
        "feed_post_reshare_disabled": false,
        "full_name": "NASA",
        "has_anonymous_profile_picture": false,
        "id": "528817151",
        "is_private": false,
        "is_unpublished": false,
        "is_verified": true,
        "pk": "528817151",
        "profile_pic_id": "1735715738009579084_528817151",
        "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_key=...",
        "show_account_transparency_details": true,
        "strong_id__": "528817151",
        "third_party_downloads_enabled": 2,
        "transparency_product_enabled": false,
        "username": "nasa"
      },
      "usertags": {
        "in": [
          {
            "position": [
              0.5
            ],
            "user": {
              "full_name": "NASA Goddard",
              "id": "3808579",
              "is_private": false,
              "is_verified": true,
              "pk": "3808579",
              "profile_pic_id": "2713502617231003089_3808579",
              "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/v/t51.2885-19/259425979_4763874963660268_347188873176140064_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=103&_nc_map=ur...",
              "strong_id__": "3808579",
              "username": "nasagoddard"
            }
          }
        ]
      },
      "video_dash_manifest": null,
      "video_duration": null,
      "video_sticker_locales": null
    }
  ],
  "more_available": true,
  "next_max_id": "sc:eyJ2ZXJzaW9uIjoxLCJoYW5kbGUiOiJuYXNhIiwidXNlcklkIjoiNTI4ODE3MTUxIiwiY3Vyc29yIjoiQVFIVFdJWG9OVFZkTmJQLURqUUlrd0tHTkZwN3FKUnprbDlEY3F6bXlxeUNoanYzVUZyUnYxQ3...",
  "num_results": 12,
  "status": "ok",
  "success": true,
  "user": {
    "fbid_v2": "17841401474538262",
    "follower_count": 104322047,
    "full_name": "NASA",
    "id": "528817151",
    "is_cannes": false,
    "is_private": false,
    "is_verified": true,
    "pk": "528817151",
    "profile_grid_display_type": "default",
    "profile_pic_id": "1735715738009579084_528817151",
    "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&_nc_cat=1&ig_cache_key=...",
    "strong_id__": "528817151",
    "username": "nasa"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[].code` | The unique shortcode identifying the post in an Instagram URL. |
| `items[].caption.text` | The full text caption associated with the post. |
| `items[].created_at` | The publication date and time represented as an ISO 8601 UTC timestamp string. |
| `items[].comment_count` | The total number of comments posted under the item. |
| `items[].carousel_media_count` | The total number of media slides included within a carousel post. |
| `items[].carousel_media[].display_uri` | The direct CDN URL for an image slide within a carousel. |
| `items[].carousel_media[].media_type` | An integer representing the media format of a carousel slide, such as 1 for an image. |
| `items[].coauthor_producers[].username` | The Instagram handle of an invited co-author or collaborator on the post. |

### Notes

- Pass the returned next_max_id value into subsequent requests to paginate through older profile posts until more_available returns false.
- Setting trim to true returns a reduced payload with fewer nested metadata fields.
- To retrieve individual conversation threads for a post code, use [Instagram Post Comments](/apis/scrapecreators/instagram-post-comments).
- To fetch short-form video timelines specifically, use [Instagram User Reels](/apis/scrapecreators/instagram-user-reels).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-user-posts.json`](../../../catalog/models/scrapecreators/instagram-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-user-posts
