# ScrapeCreators Tiktok User Videos API: pricing, parameters and code examples

`scrapecreators/tiktok-user-videos` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or TikToks.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-user-videos", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-user-videos', {'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-user-videos", {
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-user-videos", sandbase.Params{
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-user-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `handle` | string | yes | TikTok handle.  |
| `region` | string |  | Country code passed to the profile-feed source. Defaults to US. If a profile should have videos but returns none, try another relevant two-letter country code. Changing this value does not guarantee that…  |
| `sort_by` | string |  | What to sort by.  |
| `user_id` | string |  | TikTok user id. Use this for faster responses.  |
| `max_cursor` | string |  | Cursor to get more videos. Get 'max_cursor' from previous response.  |

## Details

This endpoint retrieves a list of TikTok videos published by a specific creator, including post metadata, author details, and associated audio information. Requests require either a TikTok username handle or a numeric user ID, with optional parameters to sort by latest or popular uploads. You can also paginate through results using cursor tokens or set region filtering.

### Use cases

- Archiving all video uploads and audio tracks published by a specific creator.
- Monitoring a competitor's TikTok profile to track their latest video release cadence.
- Extracting top-performing videos from an influencer account to analyze engagement patterns.
- Collecting direct CDN image and audio URLs from a creator's public post history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-user-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | TikTok handle. |
| `user_id` | string | No | TikTok user id. Use this for faster responses. |
| `sort_by` | string | No | What to sort by. |
| `max_cursor` | string | No | Cursor to get more videos. Get 'max_cursor' from previous response. |
| `region` | string | No | Country code passed to the profile-feed source. Defaults to US. If a profile should have videos but returns none, try another relevant two-letter country code. Changing this value does not guarantee that region-restricted posts will appear. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aweme_list": [
    {
      "added_sound_music_info": {
        "album": "",
        "allow_offline_music_to_detail_page": false,
        "artists": [],
        "audition_duration": 25,
        "author": "NASA",
        "author_deleted": false,
        "author_position": null,
        "avatar_medium": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_token=v3_1c4aaf06&x-expires=1797282000&x-signature=TgoxI%2BcbZ4FR2ieo1VH0ZegAJr0%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_token=v3_3a3cd9e9&x-expires=1797282000&x-signature=FHRL6QcSRbqeduejFUCWuMtTAuU%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "binded_challenge_id": 0,
        "can_be_stitched": true,
        "can_not_reuse": false,
        "collect_stat": 0,
        "commercial_right_type": 2,
        "cover_large": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=9608&refresh_token=v3_f1770681&x-expires=1797282000&x-signature=DRpMbBHZAj6BMBb0adCk3UuYAcY%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_medium": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_token=v3_1c4aaf06&x-expires=1797282000&x-signature=TgoxI%2BcbZ4FR2ieo1VH0ZegAJr0%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_token=v3_3a3cd9e9&x-expires=1797282000&x-signature=FHRL6QcSRbqeduejFUCWuMtTAuU%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "create_time": 1784664544,
        "dmv_auto_show": false,
        "duration": 25
      },
      "ai_remix_info": {
        "has_entrance": false
      },
      "aigc_info": {
        "aigc_label_type": 0,
        "created_by_ai": false
      },
      "anchors": null,
      "anchors_extras": "",
      "animated_image_info": {
        "effect": 0,
        "type": 0
      },
      "author": {
        "accept_private_policy": false,
        "account_labels": null,
        "account_region": "",
        "ad_cover_url": null,
        "advance_feature_item_order": null,
        "advanced_feature_info": null,
        "apple_account": 0,
        "authority_status": 0,
        "avatar_168x168": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:168:168:q70.heic?dr=9604&refresh_token=v3_9c150132&x-expires=1797282000&x-signature=DOA9KQya0myKfdKq7arr3ePNIJc%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_300x300": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:300:300:q70.heic?dr=9605&refresh_token=v3_875babf1&x-expires=1797282000&x-signature=HNOQkSnFQPi6lvArszF9rddl%2Fjw%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_larger": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=9608&refresh_token=v3_f1770681&x-expires=1797282000&x-signature=DRpMbBHZAj6BMBb0adCk3UuYAcY%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_medium": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_token=v3_1c4aaf06&x-expires=1797282000&x-signature=TgoxI%2BcbZ4FR2ieo1VH0ZegAJr0%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_meta_info_list": [
          {
            "avatar_category": 1,
            "avatar_meta_info": "..."
          }
        ],
        "avatar_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_token=v3_3a3cd9e9&x-expires=1797282000&x-signature=FHRL6QcSRbqeduejFUCWuMtTAuU%3D&t=223449c4&ps=87d6e48a&shp=d05b14bd&shcp=132edbea&idc=no1a&sc=avatar&s=PUBLISH"
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
        "aweme_count": 70,
        "bind_phone": "",
        "bold_fields": null,
        "can_message_follow_status_list": [
          0
        ],
        "can_set_geofencing": null
      },
      "author_enable_visual_search": true,
      "author_user_id": 7664638705177150000,
      "aweme_acl": {
        "download_general": {
          "code": 0,
          "mute": false,
          "show_type": 2,
          "transcode": 3
        },
        "download_mask_panel": {
          "code": 0,
          "mute": false,
          "show_type": 2,
          "transcode": 3
        },
        "platform_list": null,
        "press_action_list": null,
        "share_action_list": null,
        "share_general": {
          "code": 0,
          "mute": false,
          "show_type": 2,
          "transcode": 3
        },
        "share_list_status": 0
      },
      "aweme_id": "7665075736742530317",
      "aweme_type": 0,
      "banners": null,
      "behind_the_song_music_ids": null,
      "behind_the_song_video_music_ids": null,
      "bodydance_score": 0,
      "bottom_products": null,
      "branded_content_accounts": null,
      "c2pa_info": {
        "aigc_src": "",
        "c2pa_extra_data": "{\"aigc_percentage_type\":0}",
        "dedup_err": "",
        "dedup_src": "",
        "first_aigc_src": "",
        "first_src": "",
        "is_capcut": false,
        "is_tiktok": false,
        "last_aigc_src": "",
        "last_src": "",
        "total_audio": 0,
        "total_err": 0,
        "total_img": 0,
        "total_src": 0,
        "total_vid": 0,
        "upload_dur": 0
      },
      "cc_template_info": {
        "author_name": "",
        "clip_count": 0,
        "desc": "",
        "duration_milliseconds": 0,
        "related_music_id": "",
        "template_id": ""
      }
    }
  ],
  "has_more": 1,
  "max_cursor": 1794254587637,
  "status_code": 0,
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `aweme_list[]` | Array of video objects published by the targeted TikTok user. |
| `aweme_list[].create_time` | The Unix epoch timestamp indicating when the video was published. |
| `aweme_list[].added_sound_music_info.id_str` | The unique identifier string of the audio track used in the video. |
| `aweme_list[].added_sound_music_info.title` | The display title of the sound or music track associated with the video. |
| `aweme_list[].added_sound_music_info.play_url.url_list[]` | Direct URLs to stream or download the audio file in MP3 format. |
| `aweme_list[].author.avatar_larger.url_list[]` | Direct image URLs for the author's high-resolution avatar photo. |
| `aweme_list[].author.sec_uid` | The author's secure user identifier token used across TikTok services. |

### Notes

- Use `user_id` instead of `handle` to achieve faster response times when querying a profile.
- Paginate through subsequent pages by passing the `max_cursor` value returned from the previous response.
- If an account appears to have posts but returns an empty list, pass a different two-letter country code in `region` (defaults to US).
- To retrieve individual video engagement metrics or thread discussions, use [scrapecreators/tiktok-video](/apis/scrapecreators/tiktok-video) and [scrapecreators/tiktok-video-comments](/apis/scrapecreators/tiktok-video-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-user-videos.json`](../../../catalog/models/scrapecreators/tiktok-user-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-user-videos
