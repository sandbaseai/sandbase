# ScrapeCreators Tiktok Video API: pricing, parameters and code examples

`scrapecreators/tiktok-video` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches detailed data for a single TikTok video by URL, including its metadata and engagement stats.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-video", "url": "https://www.tiktok.com/@zachking/video/6768504823336815877"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-video', {'url': 'https://www.tiktok.com/@zachking/video/6768504823336815877'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-video", {
  "url": "https://www.tiktok.com/@zachking/video/6768504823336815877"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-video", sandbase.Params{
	"url": "https://www.tiktok.com/@zachking/video/6768504823336815877",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | TikTok video or photo/slideshow URL.  |
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `region` | string |  | Two-letter country code passed to the primary post source. Defaults to US. Try the creator's country if a post is unavailable. This does not guarantee a matching browser/proxy country or complete retrieval; the…  |

## Details

This API retrieves comprehensive metadata, media details, and engagement statistics for an individual TikTok video or slideshow given its URL. It returns low-level platform data such as associated audio tracks, anchor links, and creator information. An optional country code parameter can be provided to query region-specific post data.

### Use cases

- Extracting audio track metadata and playback links used in a specific TikTok post.
- Auditing anchor link attachments, movie tags, and promotional entities tied to a video.
- Verifying creator details and upload timestamps for a published video URL.
- Collecting video duration and high-precision media timing metrics for content analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@zachking/video/6768504823336815877"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | TikTok video or photo/slideshow URL. |
| `region` | string | No | Two-letter country code passed to the primary post source. Defaults to US. Try the creator's country if a post is unavailable. This does not guarantee a matching browser/proxy country or complete retrieval; the fallback source does not receive this parameter. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aweme_detail": {
    "add_yours_info": {
      "video_source": 1
    },
    "added_sound_music_info": {
      "album": "",
      "allow_offline_music_to_detail_page": false,
      "artists": [],
      "audition_duration": 18,
      "author": "Zach King",
      "author_deleted": false,
      "author_position": null,
      "avatar_medium": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p16-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=8836&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "avatar_thumb": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p16-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=8835&refresh_to..."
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
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p16-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=8837&refresh_..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "cover_medium": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p16-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=8836&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "cover_thumb": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p16-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=8835&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "create_time": 1575915343,
      "dmv_auto_show": false,
      "duration": 18
    },
    "ai_remix_info": {
      "has_entrance": false
    },
    "aigc_info": {
      "aigc_label_type": 0,
      "created_by_ai": false
    },
    "anchors": [
      {
        "actions": [],
        "anchor_strong": null,
        "component_key": "anchor_movie_tok",
        "description": "2001",
        "extra": {
          "extra_info": "{\"promotion_entity_id\":\"7450122858988535814\",\"basic_info\":{\"ip_title\":\"Harry Potter\",\"plot\":\"Your Hogwarts letter has arrived! Leave your Muggle life behind ...",
          "imdb_rating": "0",
          "is_collected": "false",
          "third_id": "7450122858988535814",
          "year": "2001"
        },
        "general_type": 1,
        "icon": {
          "height": 720,
          "uri": "tiktok-obj/anchor_movietok.png",
          "url_list": [
            "https://p16-common.tiktokcdn-us.com/tiktok-obj/anchor_movietok.png~tplv-tiktokx-origin.image?biz_tag=anchor.movie_tok&dr=9580&idc=useast5&ps=933b5bde&shcp=34ff8df6&shp=d05b14bd&t=4d5b0474"
          ],
          "url_prefix": null,
          "width": 720
        },
        "id": "7450197123116615685",
        "keyword": "Movie · Harry Potter",
        "log_extra": "{\"anchor_id\":\"7450197123116615685\",\"anchor_name\":\"Harry Potter\",\"anchor_type\":\"movie\"}",
        "schema": "aweme://lynxview?disable_bounce=1&hide_nav_bar=1&should_full_screen=1&use_forest=1&use_spark=1&url=https%3A%2F%2Flf16-gecko-source.tiktokcdn-us.com%2Fobj%2Fb...",
        "thumbnail": {
          "height": 720,
          "uri": "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-i-f93ipjrae6-tx/ea23a779ad4547b29ea4d36ad856d7e0~tplv-f93ipjrae6-thumbnail.heic?dr=9616&refresh_token=cf...",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-i-f93ipjrae6-tx/ea23a779ad4547b29ea4d36ad856d7e0~tplv-f93ipjrae6-thumbnail.heic?dr=9616&refresh_token=cf8d91d8&x-expires=1797436800&x-signature=ZP4OJk7PMj9lZ2ucHcrM64Gfjbk%3D&t=4d5b0474&ps=13740610&shp=aa000e4b&shcp=57d7afb6&idc=useast5&ftpl=1"
          ],
          "url_prefix": null,
          "width": 720
        },
        "type": 61
      }
    ],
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
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:168:168:q70.heic?dr=8833&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "avatar_300x300": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:300:300:q70.heic?dr=8834&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "avatar_larger": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=8837&refresh_..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "avatar_medium": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=8836&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "avatar_meta_info_list": [
        {
          "avatar_category": 1,
          "avatar_meta_info": {
            "avatar_source": 1
          }
        }
      ],
      "avatar_thumb": {
        "data_size": 0,
        "height": 720,
        "uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
        "url_list": [
          "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=8835&refresh_to..."
        ],
        "url_prefix": null,
        "width": 720
      },
      "avatar_uri": "tos-alisg-avt-0068/smgf5f369c884044a8df770614bbfd64717",
      "aweme_count": 0,
      "bind_phone": "",
      "bold_fields": null,
      "can_message_follow_status_list": [
        0
      ],
      "can_set_geofencing": null
    },
    "author_enable_visual_search": true,
    "author_user_id": "68616495085350913",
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
    "aweme_id": "6768504823336815877",
    "aweme_type": 0,
    "banners": [
      {
        "key": {
          "component_key": "bottom_banner_playlist"
        }
      }
    ],
    "behind_the_song_music_ids": null,
    "behind_the_song_video_music_ids": null,
    "bodydance_score": 0,
    "bottom_products": null,
    "branded_content_accounts": null,
    "cc_template_info": {
      "author_name": "",
      "clip_count": 0,
      "desc": "",
      "duration_milliseconds": 0,
      "related_music_id": "",
      "template_id": ""
    }
  },
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `aweme_detail.added_sound_music_info.id` | Unique platform ID of the audio track used in the video. |
| `aweme_detail.added_sound_music_info.title` | Display title of the music or sound used in the post. |
| `aweme_detail.added_sound_music_info.author` | Name of the artist or creator credited for the audio track. |
| `aweme_detail.added_sound_music_info.duration` | Length of the audio track in seconds. |
| `aweme_detail.added_sound_music_info.create_time` | Unix timestamp in seconds indicating when the audio track was uploaded. |
| `aweme_detail.added_sound_music_info.play_url.url_list` | Array of direct CDN URLs for streaming or downloading the audio track. |
| `aweme_detail.aigc_info.created_by_ai` | Boolean flag indicating whether the content was generated by artificial intelligence. |
| `aweme_detail.anchors[].keyword` | Descriptive tag or keyword displayed for an anchor item linked to the video. |
| `aweme_detail.anchors[].component_key` | Internal system type identifier for the attached anchor, such as anchor_movie_tok. |

### Notes

- Speech transcripts and spoken subtitles are not included in the response payload.
- If a post is unavailable, pass the creator's two-letter country code via the region parameter (defaults to US).
- Set the trim parameter to true to reduce the size of the returned response object.
- To retrieve user-level uploads or comments associated with a video, see [scrapecreators/tiktok-user-videos](/apis/scrapecreators/tiktok-user-videos) and [scrapecreators/tiktok-video-comments](/apis/scrapecreators/tiktok-video-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-video.json`](../../../catalog/models/scrapecreators/tiktok-video.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-video
