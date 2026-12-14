# ScrapeCreators Tiktok Search Videos API: pricing, parameters and code examples

`scrapecreators/tiktok-search-videos` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-search-videos", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-search-videos', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-search-videos", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-search-videos", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-search-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `query` | string | yes | Keyword to search for.  |
| `cursor` | number |  | Cursor to get more videos. Get 'cursor' from previous response.  |
| `region` | string |  | Note, this doesn't filter the tiktoks only in a specfic region, it puts the proxy there. Use it in case you want to scrape posts only available for some country. Use 2 letter country codes like US, GB, FR, etc.  |
| `sort_by` | string |  | Requested order forwarded upstream. Not reliably enforced — most-liked / date-posted may leave digg_count or create_time unsorted. When order matters, sort locally.  |
| `date_posted` | string |  | Requested post window forwarded upstream. Not reliably enforced — responses can include create_time outside the window (or match an unscoped call). When recency matters, filter create_time locally.  |

## Details

This API searches for public TikTok videos matching a specified keyword or phrase. It returns a paginated list of matching posts containing detailed video information, creator profiles, and attached audio metadata. Requests require a search query and accept optional parameters for pagination, region, and sorting.

### Use cases

- Discover trending videos and popular discussions centered on specific keywords or topics.
- Find relevant creators and viral videos for influencer marketing and brand monitoring.
- Track which background music tracks or audio clips are frequently used within a niche.
- Collect video IDs to retrieve further post details or user metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-search-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword to search for. |
| `date_posted` | string | No | Requested post window forwarded upstream. Not reliably enforced — responses can include create_time outside the window (or match an unscoped call). When recency matters, filter create_time locally. |
| `sort_by` | string | No | Requested order forwarded upstream. Not reliably enforced — most-liked / date-posted may leave digg_count or create_time unsorted. When order matters, sort locally. |
| `region` | string | No | Note, this doesn't filter the tiktoks only in a specfic region, it puts the proxy there. Use it in case you want to scrape posts only available for some country. Use 2 letter country codes like US, GB, FR, etc. |
| `cursor` | number | No | Cursor to get more videos. Get 'cursor' from previous response. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": 30,
  "has_more": 1,
  "search_item_list": [
    {
      "aweme_info": {
        "ad_aweme_source": 1,
        "added_sound_music_info": {
          "album": "Weezer (Green Album)",
          "allow_offline_music_to_detail_page": false,
          "artists": [
            "..."
          ],
          "audition_duration": 60,
          "author": "Weezer",
          "author_deleted": false,
          "author_position": null,
          "avatar_medium": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "avatar_thumb": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "binded_challenge_id": 0,
          "can_be_stitched": true,
          "can_not_reuse": false,
          "collect_stat": 0,
          "commercial_right_type": 3,
          "cover_large": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "cover_medium": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "cover_thumb": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "create_time": 1589613948,
          "dmv_auto_show": false,
          "duration": 60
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
          "ad_cover_url": null,
          "advance_feature_item_order": null,
          "advanced_feature_info": null,
          "authority_status": 0,
          "avatar_168x168": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "avatar_300x300": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "avatar_larger": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "avatar_medium": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "avatar_thumb": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": "...",
            "url_prefix": null,
            "width": 720
          },
          "avatar_uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
          "aweme_count": 0,
          "bold_fields": null,
          "can_message_follow_status_list": [
            0
          ],
          "can_set_geofencing": null,
          "cha_list": null,
          "comment_filter_status": 0,
          "comment_setting": 0,
          "commerce_user_level": 0
        },
        "author_enable_visual_search": true,
        "author_user_id": 9003822,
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
        "aweme_id": "7713603360540069133",
        "aweme_type": 0,
        "banners": [
          {
            "key": "..."
          }
        ],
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
        }
      }
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Numeric offset token to provide in subsequent requests to retrieve the next page of results. |
| `has_more` | Flag indicating whether more result pages are available (1 for true, 0 for false). |
| `search_item_list[]` | List of search result items matching the query. |
| `search_item_list[].aweme_info.added_sound_music_info.title` | Title of the audio track or original sound used in the video. |
| `search_item_list[].aweme_info.added_sound_music_info.author` | Artist or account name credited for the audio track. |
| `search_item_list[].aweme_info.added_sound_music_info.duration` | Duration of the attached audio track in seconds. |
| `search_item_list[].aweme_info.added_sound_music_info.user_count` | Total count of TikTok videos that have used this audio track. |
| `search_item_list[].aweme_info.aigc_info.created_by_ai` | Boolean flag indicating whether the video is marked as AI-generated content. |

### Notes

- To paginate through search results, pass the integer value from 'cursor' into the 'cursor' parameter of your next request.
- The 'date_posted' and 'sort_by' filters are not consistently enforced by the upstream platform; filter or sort by post creation timestamps locally if strict chronology is required.
- Use two-letter country codes (such as 'US', 'GB', or 'FR') in the 'region' parameter to access search results restricted to or localized for specific countries.
- To retrieve comment threads or full individual post metrics for discovered videos, use [TikTok Video Comments](/apis/scrapecreators/tiktok-video-comments) or [TikTok Video](/apis/scrapecreators/tiktok-video).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-search-videos.json`](../../../catalog/models/scrapecreators/tiktok-search-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-search-videos
