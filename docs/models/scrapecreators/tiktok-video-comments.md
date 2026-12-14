# ScrapeCreators Tiktok Video Comments API: pricing, parameters and code examples

`scrapecreators/tiktok-video-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-video-comments", "url": "https://www.tiktok.com/@zachking/video/6768504823336815877"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-video-comments', {'url': 'https://www.tiktok.com/@zachking/video/6768504823336815877'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-video-comments", {
  "url": "https://www.tiktok.com/@zachking/video/6768504823336815877"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-video-comments", sandbase.Params{
	"url": "https://www.tiktok.com/@zachking/video/6768504823336815877",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-video-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | TikTok video URL.  |
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `cursor` | number |  | Cursor to get more comments. Get 'cursor' from previous response.  |

## Details

This API retrieves comments and comment metadata from a TikTok video using its direct URL. It returns a paginated list of comment records alongside author details, interaction counts, and cursor tokens for subsequent pages.

### Use cases

- Track viewer feedback and general sentiment on specific TikTok video posts.
- Identify top-liked community remarks and creator-liked comments on viral videos.
- Collect audience response text for brand safety and product reception analysis.
- Extract public commenter user profiles and follower identifiers for engagement tracking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-video-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@zachking/video/6768504823336815877"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | TikTok video URL. |
| `cursor` | number | No | Cursor to get more comments. Get 'cursor' from previous response. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alias_comment_deleted": false,
  "cache_status": -1,
  "comments": [
    {
      "allow_download_photo": true,
      "author_pin": false,
      "aweme_id": "6768504823336815877",
      "cid": "6768553522389663750",
      "collect_stat": 0,
      "comment_language": "un",
      "comment_post_item_ids": null,
      "content_type": 1,
      "create_time": 1575926675,
      "digg_count": 137571,
      "fold_status": -1,
      "image_list": null,
      "is_author_digged": true,
      "is_comment_translatable": false,
      "is_high_purchase_intent": false,
      "label_list": [
        {
          "text": "作成者がいいねした",
          "type": 20
        }
      ],
      "no_show": false,
      "reply_comment": null,
      "reply_comment_total": 356,
      "reply_id": "0",
      "reply_to_reply_id": "0",
      "seeking_help_model_type": 0,
      "service_id": "0",
      "share_info": {
        "acl": {
          "add_to_story_code": 0,
          "code": 0,
          "extra": "{}"
        },
        "desc": "King Science’s comment: this guy is so creative like wow",
        "title": "They rejected my application to Hogwarts but I still found a way to be a wizard. 🧹#illusion #magic #harrypotter",
        "url": "https://m.tiktok.com/v/6768504823336815877.html?_d=0&comment_author_id=6728594895558771717&preview_pb=0&share_comment_id=6768553522389663750&share_item_id=67..."
      },
      "sort_tags": "{\"author_digg\":1}",
      "status": 1,
      "stick_position": 0,
      "text": "this guy is so creative like wow",
      "text_extra": [],
      "text_to_image_item_ids": null,
      "thread_has_more": false,
      "thread_id": 0,
      "trans_btn_style": 0,
      "translated_text_extra": null,
      "update_reason": "tcs_comment_verify",
      "user": {
        "account_labels": null,
        "ad_cover_url": null,
        "advance_feature_item_order": null,
        "advanced_feature_info": null,
        "avatar_thumb": {
          "uri": "tos-useast8-avt-0068-tx2/cd1f97a47ed0135d5dc1da7d396a0b2c",
          "url_list": [
            "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-avt-0068-tx2/cd1f97a47ed0135d5dc1da7d396a0b2c~tplv-tiktokx-cropcenter:100:100.jpg?dr=9640&refresh_token=..."
          ],
          "url_prefix": null
        },
        "bold_fields": null,
        "can_message_follow_status_list": null,
        "can_set_geofencing": null,
        "cha_list": null,
        "cover_url": null,
        "custom_verify": "人気のクリエイター",
        "enterprise_verify_reason": "",
        "events": null,
        "followers_detail": null,
        "geofencing": null,
        "homepage_bottom_toast": null,
        "item_list": null,
        "mutual_relation_avatars": null,
        "need_points": null,
        "nickname": "King Science",
        "platform_sync_info": null,
        "predicted_age_group": "-1",
        "relative_users": null,
        "search_highlight": null,
        "sec_uid": "MS4wLjABAAAAmXTr7Rh6w3AWfFFVLAtVFMw-IdYmFaskDqorypeHGA5wHCdZmCu430ez1kpop-c3",
        "shield_edit_field_info": null,
        "type_label": null,
        "uid": "6728594895558771717",
        "unique_id": "king.science",
        "user_profile_guide": null,
        "user_tags": null,
        "white_cover_url": null
      },
      "user_buried": false,
      "user_digged": 0
    }
  ],
  "cursor": 50,
  "extra": {
    "api_debug_info": null,
    "fatal_item_ids": null,
    "now": 1797263299000
  },
  "has_filtered_comments": 0,
  "has_more": 1,
  "log_pb": {
    "impr_id": "20261214154819F6289D9AE2DF7B0753EC"
  },
  "reply_style": 2,
  "status_code": 0,
  "status_msg": "",
  "success": true,
  "top_gifts": null,
  "total": 796950
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments[].cid` | The unique identifier string for the comment. |
| `comments[].text` | The raw text body of the comment posted by the user. |
| `comments[].create_time` | The comment publication timestamp in Unix epoch seconds. |
| `comments[].digg_count` | The total number of likes (diggs) the comment has received. |
| `comments[].reply_comment_total` | The count of direct replies posted to this comment. |
| `comments[].is_author_digged` | Boolean indicating whether the video's creator liked this comment. |
| `comments[].user.uid` | The unique numeric string ID of the comment author's TikTok profile. |
| `comments[].user.unique_id` | The TikTok handle or username of the commenter. |
| `comments[].user.nickname` | The display name of the commenter. |

### Notes

- Pass the numeric `cursor` value returned in the response to retrieve the next page of comments.
- Set `trim` to `true` in the request body to reduce the size of the returned JSON payload.
- To retrieve parent post details such as video statistics or creator metadata, use [scrapecreators/tiktok-video](/apis/scrapecreators/tiktok-video).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-video-comments.json`](../../../catalog/models/scrapecreators/tiktok-video-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-video-comments
