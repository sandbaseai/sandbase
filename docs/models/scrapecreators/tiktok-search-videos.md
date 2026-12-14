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

A list under search_item_list, one row per item. The response also carries success, cursor. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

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
            {
              "avatar": {
                "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
                "url_list": [
                  "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e~tplv-tiktokx-cropcenter-q:168:168:q70.heic?dr=8833&refresh_..."
                ],
                "url_prefix": null
              },
              "enter_type": 2,
              "follow_status": 0,
              "follower_status": 0,
              "handle": "weezer",
              "is_block": false,
              "is_blocked": false,
              "is_private_account": false,
              "is_verified": true,
              "is_visible": false,
              "nick_name": "weezer",
              "sec_uid": "MS4wLjABAAAAcXKcyFlagBg9GoLPwVKBi9CCw7nqG0g-mByDrG7m5BliPA53G6-hInXR9Lj3N3Mp",
              "status": 1,
              "uid": "6701702680856855557"
            }
          ],
          "audition_duration": 60,
          "author": "Weezer",
          "author_deleted": false,
          "author_position": null,
          "avatar_medium": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=8836&refresh_..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "avatar_thumb": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=8835&refresh_..."
            ],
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
            "url_list": [
              "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:720:720.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "cover_medium": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": [
              "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:200:200.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "cover_thumb": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": [
              "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:100:100.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "create_time": 1589613948,
          "dmv_auto_show": false,
          "duration": 60,
          "duration_high_precision": {
            "audition_duration_precision": 60,
            "duration_precision": 60,
            "shoot_duration_precision": 60,
            "video_duration_precision": 60
          },
          "external_song_info": [],
          "extra": "{\"aed_music_dur\":19.96,\"amplitude_peak\":1.0034919,\"apple_song_id\":1440916787,\"beats\":{\"audio_effect_onset\":\"https://sf19.tiktokcdn-us.com/obj/tos-alisg-v-277...",
          "has_commerce_right": false,
          "has_commerce_right_strict": false,
          "has_human_voice": false,
          "id": 6826761248797886000,
          "id_str": "6826761248797886465",
          "is_audio_url_with_cookie": false,
          "is_author_artist": true,
          "is_commerce_music": true,
          "is_commerce_music_strict": true,
          "is_matched_metadata": false,
          "is_original": false,
          "is_original_sound": false,
          "is_pgc": true,
          "is_play_music": true,
          "is_shooting_allow": true,
          "language": "English",
          "log_extra": "{\"meta_song_matched_type\":\"pgc\",\"ttm_matched_type\":\"\",\"ttm_track_id\":\"\",\"matched_meta_song_id\":\"\",\"vid\":\"\",\"owner_id\":\"\"}",
          "lyric_short_position": null,
          "matched_song": {
            "author": "Weezer",
            "chorus_info": {
              "duration_ms": 16896,
              "start_ms": 92352
            },
            "choruses": null,
            "cover_medium": {
              "height": 720,
              "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
              "url_list": [
                "https://p19-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:200:200.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
              ],
              "url_prefix": null,
              "width": 720
            },
            "full_duration": 200307,
            "h5_url": "",
            "id": "6732419677965780993",
            "performers": null,
            "title": "Island In The Sun",
            "verses": null
          },
          "meme_song_info": {},
          "mid": "6826761248797886465",
          "multi_bit_rate_play_info": null,
          "music_group_use_count": 0,
          "music_group_v3_ids": [
            6814885957012031000
          ],
          "music_release_info": {
            "group_release_date": 978307200,
            "is_new_release_song": false
          },
          "music_ugid": 7447778747014483000,
          "music_ugid_use_count": 0,
          "mute_share": false,
          "offline_desc": "",
          "owner_handle": "",
          "owner_nickname": "",
          "play_url": {
            "height": 720,
            "uri": "https://sf19.tiktokcdn-us.com/obj/tos-alisg-ve-2774/ocYUP26MAhXi0SqxWkpEjgZ3i1YS6PAKBIoOr",
            "url_list": [
              "https://sf19.tiktokcdn-us.com/obj/tos-alisg-ve-2774/ocYUP26MAhXi0SqxWkpEjgZ3i1YS6PAKBIoOr"
            ],
            "url_prefix": null,
            "width": 720
          },
          "position": null,
          "prevent_download": false,
          "preview_end_time": 0,
          "preview_start_time": 0,
          "recommend_status": 100,
          "same_group_id_v3": 6814885957012031000,
          "search_highlight": null,
          "shoot_duration": 60,
          "sim_group_id_v3": 212118274,
          "source_platform": 10033,
          "status": 1,
          "strong_beat_url": {
            "height": 720,
            "uri": "https://sf19.tiktokcdn-us.com/obj/tos-alisg-v-2774/okPiiFCzGDRFTMaq1AAsF3RGIfpPTeBEvOIAeA",
            "url_list": [
              "https://sf19.tiktokcdn-us.com/obj/tos-alisg-v-2774/okPiiFCzGDRFTMaq1AAsF3RGIfpPTeBEvOIAeA"
            ],
            "url_prefix": null,
            "width": 720
          },
          "style_value": [
            154
          ],
          "tag_list": null,
          "tag_list_v2": null,
          "theme_tags": [
            "Travel"
          ],
          "theme_value": [
            7
          ],
          "title": "Island In The Sun",
          "tt_to_dsp_song_infos": null,
          "uncert_artists": null,
          "user_count": 653013,
          "video_duration": 60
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
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3~tplv-tiktokx-cropcenter-q:168:168:q70.heic?dr=8833&refresh_..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "avatar_300x300": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3~tplv-tiktokx-cropcenter-q:300:300:q70.heic?dr=8834&refresh_..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "avatar_larger": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=8837&refres..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "avatar_medium": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=8836&refresh_..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "avatar_thumb": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3",
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/7de10bb2b4063303a1dbe4f6b15321f3~tplv-tiktokx-cropcenter-q:100:100:q70.heic?biz_tag=musicall..."
            ],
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
          "commerce_user_level": 0,
          "cover_url": null,
          "custom_verify": "",
          "cv_level": "3",
          "download_prompt_ts": 1552972537,
          "enabled_filter_all_comments": false,
          "enterprise_verify_reason": "",
          "events": null,
          "fake_data_info": {},
          "fb_expire_time": 0,
          "follow_status": 0,
          "follower_count": 61139,
          "follower_status": 0,
          "followers_detail": null,
          "following_count": 132,
          "friends_status": 0,
          "geofencing": null,
          "hide_search": true,
          "homepage_bottom_toast": null,
          "ins_id": "",
          "is_ad_fake": false,
          "is_block": false,
          "is_discipline_member": false,
          "is_mute": 0,
          "is_mute_lives": 0,
          "is_mute_non_story_post": 0,
          "is_mute_story": 0,
          "is_mute_thought": 0,
          "is_star": false,
          "item_list": null,
          "live_agreement": 0,
          "live_commerce": false,
          "live_verify": 0,
          "mention_status": 1,
          "mutual_relation_avatars": null,
          "name_field": "nickname",
          "need_points": null,
          "need_recommend": 0,
          "nickname": "GobbleACoffee - Ty",
          "platform_sync_info": null,
          "prevent_download": false,
          "qa_status": 0,
          "relative_users": null,
          "reply_with_video_flag": 4,
          "room_id": 0,
          "search_highlight": null,
          "search_user_desc": "gobbleacoffee",
          "search_user_name": "GobbleACoffee - Ty",
          "sec_uid": "MS4wLjABAAAA1hUMkQBB6Md30TerScZHraJ51M4h9SoalOqxUKTsOgc",
          "secret": 0,
          "shield_comment_notice": 0,
          "shield_digg_notice": 0,
          "shield_edit_field_info": null,
          "shield_follow_notice": 0,
          "short_id": "0",
          "show_image_bubble": false,
          "special_account": {
            "special_account_list": null
          },
          "special_lock": 1,
          "status": 1,
          "stitch_setting": 0,
          "story_status": 0,
          "total_favorited": 0,
          "type_label": null,
          "uid": "9003822",
          "unique_id": "gobbleacoffee",
          "user_canceled": false,
          "user_mode": 1,
          "user_now_pack_info": {},
          "user_period": 0,
          "user_profile_guide": null,
          "user_rate": 1,
          "user_spark_info": {},
          "user_tags": null,
          "verification_type": 0,
          "verify_info": "",
          "video_icon": {
            "height": 720,
            "uri": "",
            "url_list": [],
            "url_prefix": null,
            "width": 720
          },
          "white_cover_url": null,
          "with_commerce_entry": false,
          "with_shop_entry": false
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
            "key": {
              "component_key": "bottom_banner_search_rs"
            }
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
        },
        "cc_template_info": {
          "author_name": "",
          "clip_count": 0,
          "desc": "",
          "duration_milliseconds": 0,
          "related_music_id": "",
          "template_id": ""
        },
        "cha_list": [
          {
            "author": {
              "account_labels": null,
              "ad_cover_url": null,
              "advance_feature_item_order": null,
              "advanced_feature_info": null,
              "bold_fields": null,
              "can_message_follow_status_list": null,
              "can_set_geofencing": null,
              "cha_list": null,
              "cover_url": null,
              "events": null,
              "followers_detail": null,
              "geofencing": null,
              "homepage_bottom_toast": null,
              "item_list": null,
              "mutual_relation_avatars": null,
              "need_points": null,
              "platform_sync_info": null,
              "relative_users": null,
              "search_highlight": null,
              "shield_edit_field_info": null,
              "type_label": null,
              "user_profile_guide": null,
              "user_tags": null,
              "white_cover_url": null
            },
            "banner_list": null,
            "cha_attrs": null,
            "cha_name": "CoffeeTok",
            "cid": "1605577735356417",
            "collect_stat": 0,
            "connect_music": [],
            "desc": "If words can't espresso how much coffee means to you, show us with a TikTok! #CoffeeTok",
            "extra_attr": {
              "is_live": false
            },
            "hashtag_profile": "tiktok-obj/42c21f1143f398743f3b0c296650fc58.jpeg",
            "is_challenge": 0,
            "is_commerce": false,
            "is_pgcshow": false,
            "schema": "aweme://aweme/challenge/detail?cid=1605577735356417",
            "search_highlight": null,
            "share_info": {
              "bool_persist": 0,
              "now_invitation_card_image_urls": null,
              "share_desc": "Check out #coffeetok on TikTok!",
              "share_desc_info": "Check out #coffeetok on TikTok!",
              "share_quote": "",
              "share_signature_desc": "",
              "share_signature_url": "",
              "share_title": "It is a becoming a big trend on TikTok now! Click here: coffeetok",
              "share_title_myself": "",
              "share_title_other": "",
              "share_url": "https://www.tiktok.com/tag/coffeetok?_r=1&name=coffeetok&u_code=f0h2b817i8jamj&_d=f0h40ek5989h26&share_challenge_id=1605577735356417&sharer_language=en&sourc..."
            },
            "show_items": null,
            "sub_type": 0,
            "type": 2,
            "use_count": 0,
            "user_count": 0,
            "view_count": 0
          }
        ],
        "challenge_position": null,
        "cmt_swt": false,
        "collect_stat": 0,
        "comment_at_tako_info": {
          "show_tako_account": 0
        },
        "comment_config": {
          "comment_panel_show_tab_config": {
            "comment_tab_info_config": [
              {
                "priority": 100,
                "tab_id": 2,
                "tab_name": "like_list"
              }
            ],
            "max_tab_count": 3
          },
          "comment_top_bar_component": [
            {
              "action": {
                "click_hot_area_type": 2,
                "schema": "//search"
              },
              "biz_id": "5536972329542302538",
              "biz_type": 10,
              "desc_prefix": {
                "content": "Search:"
              },
              "desc_suffix": {
                "content": "brown sugar iced shaken espresso"
              },
              "extra": "",
              "name": "search_keywords",
              "tail_icon": {
                "is_local": true,
                "local_type": 1
              },
              "template_type": 2,
              "tracer_info": ""
            }
          ],
          "emoji_recommend_list": [
            {
              "emoji": "😁",
              "emoji_id": "smiley01_lol",
              "emoji_id_score": 11,
              "score": 11
            }
          ],
          "has_author_comment": true,
          "has_visual_comment": true,
          "long_press_recommend_list": null,
          "preload": {
            "preds": "{\"item_post_comment\":0.00016629011194650337}",
            "type": -1
          },
          "quick_comment": {
            "enabled": true,
            "rec_level": 0
          },
          "quick_comment_emoji_recommend_list": null,
          "social_quick_comment": {
            "enabled": false,
            "rec_metrics": {
              "non_social_enabled": "true",
              "p_comment": "0",
              "p_skip": "0",
              "p_stay_time": "0"
            }
          },
          "zero_comment_button_config": {
            "background_url": {
              "url_list": [
                "https://sf16-muse-va.ibytedtos.com/obj/search-static-maliva/maliva/gn6gf8xt1757574524464"
              ],
              "url_prefix": null
            },
            "background_url_for_black": {
              "url_list": [
                "https://sf16-muse-va.ibytedtos.com/obj/search-static-maliva/maliva/x9tcc9941757574581693"
              ],
              "url_prefix": null
            },
            "image_type": 1,
            "zero_comment_button_enable": true,
            "zero_comment_button_main_text": "Start the conversation",
            "zero_comment_button_text": "Comment"
          }
        },
        "comment_topbar_info": null,
        "commerce_config_data": null,
        "commerce_info": {
          "ad_source": 1,
          "adv_promotable": true,
          "auction_ad_invited": false,
          "branded_content_type": 0,
          "is_diversion_ad": 0,
          "organic_log_extra": "{\"req_id\":\"20261213212337386028DA16C6FACDB429\"}",
          "with_comment_filter_words": false
        },
        "content_desc": "[\"If you add…\",\"\",\"Brown Sugar Shaken Espresso\",\"• Brown sugar\",\"• Pinch of flaky sea salt\",\"• 2 shots of espresso\",\"• Ice\",\"• Shake until nice and foamy\",\"\"...",
        "content_desc_extra": [
          {
            "end": 10,
            "hashtag_id": "1605577735356417",
            "hashtag_name": "coffeetok",
            "is_commerce": false,
            "line_idx": 18,
            "start": 0,
            "tag_id": "260",
            "type": 1
          }
        ],
        "content_level": 1,
        "content_model": {
          "base": {
            "status": {
              "rate_info": {
                "minor_risk": {
                  "p0": 0,
                  "p1": 0,
                  "p2": 0
                }
              }
            }
          },
          "custom_biz": {
            "aweme_trace": "20261213212337386028DA16C6FACDB429",
            "high_quality_boost_info": {
              "description": "",
              "is_high_quality_post": false,
              "link": ""
            },
            "high_quality_boost_info_v2": {}
          },
          "standard_biz": {
            "ai_comment_photo": {
              "enable_comment": true
            },
            "e_commerce": {
              "ttec_content_tag": {
                "recommendation_tag_consumer_str": "",
                "recommendation_tag_creator_str": ""
              }
            },
            "interaction": {
              "collect": {
                "creation_ideas_info": {
                  "eligible": false
                }
              }
            },
            "local_alliance_info": {
              "alliance_item_label_text": "",
              "alliance_item_label_type": 0
            },
            "penalty_context": {
              "arb_content_safety_status": 102,
              "aweme_type": 0,
              "conclu_calculated_time": 1797197019071,
              "conclu_lifecycle_reason": 1101,
              "conclu_lifecycle_status": 1100,
              "conclu_refine_reason": 1101,
              "display_penalty_type": 0,
              "display_policy": 0,
              "display_ui_type": 0,
              "ec_global_verdict": 1,
              "is_visitor_owner": false,
              "libra_flags": 1,
              "reviewed": 0,
              "status": 102,
              "tns_status": 102,
              "video_status": 10
            },
            "tts_voice_info": {
              "tts_voice_attr": "[]",
              "tts_voice_reuse_params": ""
            },
            "vc_filter_info": {
              "vc_filter_attr": "[]"
            }
          }
        },
        "content_original_type": 1,
        "content_size_type": 1,
        "content_type": "video",
        "cover_labels": null,
        "create_time": 1795963296,
        "create_time_utc": "2026-11-29T14:41:36.000Z",
        "creation_info": {
          "creation_used_functions": [
            "high_quality_upload"
          ]
        },
        "creator_ai_comment": {
          "eligible_video": false,
          "has_ai_topic": false,
          "not_eligible_reason": 213
        },
        "desc": "If you add… Brown Sugar Shaken Espresso • Brown sugar • Pinch of flaky sea salt • 2 shots of espresso • Ice • Shake until nice and foamy To assemble • Pour y...",
        "desc_language": "en",
        "disable_search_trending_bar": false,
        "distance": "",
        "distribute_type": 1,
        "ecosystem_perception_enhancement": null,
        "follow_up_item_id_groups": "",
        "follow_up_publish_from_id": -1,
        "geofencing": null,
        "geofencing_regions": null,
        "green_screen_materials": null,
        "group_id": "7713603360540069133",
        "group_id_list": {
          "GroupdIdList0": [
            7713603360540069000
          ],
          "GroupdIdList1": [
            7713603360540069000
          ]
        },
        "has_danmaku": false,
        "has_ever_advertised": true,
        "has_promote_entry": 2,
        "has_vs_entry": false,
        "have_dashboard": false,
        "hybrid_label": null,
        "image_infos": null,
        "interact_permission": {
          "allow_adding_as_post": {
            "status": 0
          },
          "allow_adding_to_story": 0,
          "allow_create_sticker": {
            "status": 2
          },
          "allow_story_switch_to_post": {
            "status": 1
          },
          "duet": 0,
          "duet_privacy_setting": 0,
          "stitch": 0,
          "stitch_privacy_setting": 0,
          "upvote": 0
        },
        "interaction_stickers": [
          {
            "attr": "",
            "auto_video_caption_info": {
              "auto_captions": [
                {
                  "language": "en",
                  "url": {
                    "url_list": [
                      ""
                    ],
                    "url_prefix": null
                  }
                }
              ],
              "is_translatable": false,
              "location": 0,
              "utterances": null
            },
            "index": 0,
            "is_non_global": false,
            "is_non_global_v2": false,
            "material_index": 0,
            "track_info": "[{\"x\":0.5,\"end_time\":11640,\"y\":0.5,\"h\":0.1285,\"start_time\":8580,\"isRatioCoord\":true,\"r\":0,\"w\":0.6584,\"s\":0.7428}]",
            "type": 20
          }
        ],
        "is_ad": true,
        "is_ads": false,
        "is_close_friends_only": false,
        "is_description_translatable": true,
        "is_eligible_for_commission": false,
        "is_hash_tag": 1,
        "is_nff_or_nr": false,
        "is_on_this_day": 0,
        "is_paid_content": false,
        "is_paid_partnership": false,
        "is_pgcshow": false,
        "is_preview": 0,
        "is_relieve": false,
        "is_text_sticker_translatable": true,
        "is_title_translatable": false,
        "is_top": 0,
        "is_vr": false,
        "item_allow_ai_remix": 2,
        "item_comment_settings": 0,
        "item_duet": 0,
        "item_react": 0,
        "item_stitch": 0,
        "label_top": {
          "height": 720,
          "uri": "tiktok-obj/1598708589477025.PNG",
          "url_list": [
            "https://p16-common.tiktokcdn-us.com/tiktok-obj/1598708589477025.PNG~tplv-tiktokx-origin.image?dr=9580&t=4d5b0474&ps=933b5bde&shp=d05b14bd&shcp=34ff8df6&idc=u..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "label_top_text": null,
        "long_video": null,
        "main_arch_common": "",
        "mask_infos": [],
        "meme_reg_info": {},
        "misc_info": "{}",
        "muf_comment_info_v2": null,
        "music": {
          "album": "Weezer (Green Album)",
          "allow_offline_music_to_detail_page": false,
          "artists": [
            {
              "avatar": {
                "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
                "url_list": [
                  "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e~tplv-tiktokx-cropcenter-q:168:168:q70.heic?dr=8833&refresh_..."
                ],
                "url_prefix": null
              },
              "enter_type": 2,
              "follow_status": 0,
              "follower_status": 0,
              "handle": "weezer",
              "is_block": false,
              "is_blocked": false,
              "is_private_account": false,
              "is_verified": true,
              "is_visible": false,
              "nick_name": "weezer",
              "sec_uid": "MS4wLjABAAAAcXKcyFlagBg9GoLPwVKBi9CCw7nqG0g-mByDrG7m5BliPA53G6-hInXR9Lj3N3Mp",
              "status": 1,
              "uid": "6701702680856855557"
            }
          ],
          "audition_duration": 60,
          "author": "Weezer",
          "author_deleted": false,
          "author_position": null,
          "avatar_medium": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=8836&refresh_..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "avatar_thumb": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/17ec733a91fcb00c63f784d7079fd59e~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=8835&refresh_..."
            ],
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
            "url_list": [
              "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:720:720.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "cover_medium": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": [
              "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:200:200.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "cover_thumb": {
            "height": 720,
            "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
            "url_list": [
              "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:100:100.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "create_time": 1589613948,
          "dmv_auto_show": false,
          "duration": 60,
          "duration_high_precision": {
            "audition_duration_precision": 60,
            "duration_precision": 60,
            "shoot_duration_precision": 60,
            "video_duration_precision": 60
          },
          "external_song_info": [],
          "extra": "{\"aed_music_dur\":19.96,\"amplitude_peak\":1.0034919,\"apple_song_id\":1440916787,\"beats\":{\"audio_effect_onset\":\"https://sf19.tiktokcdn-us.com/obj/tos-alisg-v-277...",
          "has_commerce_right": false,
          "has_commerce_right_strict": false,
          "has_human_voice": false,
          "id": 6826761248797886000,
          "id_str": "6826761248797886465",
          "is_audio_url_with_cookie": false,
          "is_author_artist": true,
          "is_commerce_music": true,
          "is_commerce_music_strict": true,
          "is_matched_metadata": false,
          "is_original": false,
          "is_original_sound": false,
          "is_pgc": true,
          "is_play_music": true,
          "is_shooting_allow": true,
          "language": "English",
          "log_extra": "{\"meta_song_matched_type\":\"pgc\",\"ttm_matched_type\":\"\",\"ttm_track_id\":\"\",\"matched_meta_song_id\":\"\",\"vid\":\"\",\"owner_id\":\"\"}",
          "lyric_short_position": null,
          "matched_song": {
            "author": "Weezer",
            "chorus_info": {
              "duration_ms": 16896,
              "start_ms": 92352
            },
            "choruses": null,
            "cover_medium": {
              "height": 720,
              "uri": "tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9",
              "url_list": [
                "https://p19-common.tiktokcdn-us.com/tos-alisg-v-2774/oIQ6Zp3vmEQAtABjkBOFrAIEEeDAJZCCGgfYg9~tplv-tiktokx-cropcenter:200:200.jpeg?dr=9584&t=4d5b0474&ps=933b5b..."
              ],
              "url_prefix": null,
              "width": 720
            },
            "full_duration": 200307,
            "h5_url": "",
            "id": "6732419677965780993",
            "performers": null,
            "title": "Island In The Sun",
            "verses": null
          },
          "meme_song_info": {},
          "mid": "6826761248797886465",
          "multi_bit_rate_play_info": null,
          "music_group_use_count": 0,
          "music_group_v3_ids": [
            6814885957012031000
          ],
          "music_release_info": {
            "group_release_date": 978307200,
            "is_new_release_song": false
          },
          "music_ugid": 7447778747014483000,
          "music_ugid_use_count": 0,
          "mute_share": false,
          "mute_type": 0,
          "offline_desc": "",
          "owner_handle": "",
          "owner_nickname": "",
          "play_url": {
            "height": 720,
            "uri": "https://sf19.tiktokcdn-us.com/obj/tos-alisg-ve-2774/ocYUP26MAhXi0SqxWkpEjgZ3i1YS6PAKBIoOr",
            "url_list": [
              "https://sf19.tiktokcdn-us.com/obj/tos-alisg-ve-2774/ocYUP26MAhXi0SqxWkpEjgZ3i1YS6PAKBIoOr"
            ],
            "url_prefix": null,
            "width": 720
          },
          "position": null,
          "prevent_download": false,
          "preview_end_time": 0,
          "preview_start_time": 0,
          "recommend_status": 100,
          "same_group_id_v3": 6814885957012031000,
          "search_highlight": null,
          "shoot_duration": 60,
          "sim_group_id_v3": 212118274,
          "source_platform": 10033,
          "status": 1,
          "strong_beat_url": {
            "height": 720,
            "uri": "https://sf19.tiktokcdn-us.com/obj/tos-alisg-v-2774/okPiiFCzGDRFTMaq1AAsF3RGIfpPTeBEvOIAeA",
            "url_list": [
              "https://sf19.tiktokcdn-us.com/obj/tos-alisg-v-2774/okPiiFCzGDRFTMaq1AAsF3RGIfpPTeBEvOIAeA"
            ],
            "url_prefix": null,
            "width": 720
          },
          "style_value": [
            154
          ],
          "tag_list": null,
          "tag_list_v2": null,
          "theme_tags": [
            "Travel"
          ],
          "theme_value": [
            7
          ],
          "title": "Island In The Sun",
          "tt_to_dsp_song_infos": null,
          "uncert_artists": null,
          "user_count": 653013,
          "video_duration": 60
        },
        "music_begin_time_in_ms": 0,
        "music_end_time_in_ms": 19993,
        "music_selected_from": "edit_page_recent",
        "music_title_style": 0,
        "music_volume": "15.000001",
        "need_trim_step": false,
        "need_vs_entry": false,
        "nickname_position": null,
        "no_selected_music": false,
        "operator_boost_info": null,
        "origin_comment_ids": null,
        "origin_volume": "100.000000",
        "original_client_text": {
          "markup_text": "If you add…<br><br>Brown Sugar Shaken Espresso<br>• Brown sugar<br>• Pinch of flaky sea salt<br>• 2 shots of espresso<br>• Ice<br>• Shake until nice and foam...",
          "text_extra": [
            {
              "hashtag_id": "1605577735356417",
              "hashtag_name": "coffeetok",
              "is_commerce": false,
              "tag_id": "260",
              "type": 1
            }
          ]
        },
        "paid_content_info": {
          "paid_collection_id": 0
        },
        "picked_users": [],
        "playlist_blocked": false,
        "poi_re_tag_signal": 0,
        "position": null,
        "prevent_download": false,
        "products_info": null,
        "promote": {
          "extra": "{\"is_self_post\":false,\"page_source\":\"search\",\"share_panel_icon_text_key\":\"\",\"store_country_code\":\"US\",\"traffic_level\":0}",
          "is_show_video_view": false,
          "promote_traffic_tag": {
            "need_track": false,
            "traffic_level": 0,
            "version": "2025v1"
          },
          "video_view_count": 0,
          "video_view_schema": ""
        },
        "promote_capcut_toggle": 0,
        "promote_icon_text": "Promote",
        "promote_toast": "Can’t promote due to audio copyright issue",
        "promote_toast_key": "reason_cannot_promote_music",
        "question_list": null,
        "quick_reply_emojis": [
          "😍"
        ],
        "rate": 12,
        "reference_tts_voice_ids": null,
        "reference_voice_filter_ids": null,
        "region": "US",
        "retry_type": 0,
        "right_products": null,
        "risk_infos": {
          "content": "",
          "risk_sink": false,
          "type": 0,
          "vote": false,
          "warn": false
        },
        "search_desc": "If you add... Brown Sugar Shaken Espresso • Brown sugar • Pinch of flaky sea salt • 2 shots of espresso • Ice • Shake until nice and foamy To assemble • Pour...",
        "search_highlight": [],
        "share_info": {
          "bool_persist": 0,
          "now_invitation_card_image_urls": null,
          "share_desc": "Check out GobbleACoffee - Ty's video! #TikTok",
          "share_desc_info": "TikTok: Make Every Second CountCheck out GobbleACoffee - Ty’s video! #TikTok > ",
          "share_link_desc": "",
          "share_quote": "",
          "share_signature_desc": "",
          "share_signature_url": "",
          "share_title": "Check out GobbleACoffee - Ty’s video! #TikTok > ",
          "share_title_myself": "",
          "share_title_other": "",
          "share_url": "https://www.tiktok.com/@gobbleacoffee/video/7713603360540069133?_r=1&u_code=f0h2b817i8jamj&preview_pb=0&sharer_language=en&_d=f0h40ek5989h26&share_item_id=77...",
          "whatsapp_desc": "Download TikTok and watch more fun videos:"
        },
        "share_url": "https://www.tiktok.com/@gobbleacoffee/video/7713603360540069133?_r=1&u_code=f0h2b817i8jamj&preview_pb=0&sharer_language=en&_d=f0h40ek5989h26&share_item_id=77...",
        "shoot_tab_name": "photo",
        "shop_product_url": null,
        "smart_search_info": {
          "ai_overview_intent_type": 1,
          "ask_tako_intent_type": 0,
          "find_similar_intent_type": 0,
          "related_videos_intent_type": 0,
          "tea_data": {
            "s_s_has_tako_stat": 0
          },
          "title_smart_search_panel_type": 0
        },
        "social_interaction_blob": {
          "auxiliary_model_content": "ChIKBPCfmI0KBPCfmIIKBPCfmLMaBAoAEgA="
        },
        "solaria_profile": {
          "profile": "{\"PACK_VOD:audio_effect_info_android_v2\":\"{\\\"29\\\": 0.00011902946122470115, \\\"30\\\": 0.0003688880730176355, \\\"32\\\": 0.0003560473377883382, \\\"34\\\": 0.0002336648..."
        },
        "sort_label": "",
        "standard_component_info": {
          "banner_enabled": true
        },
        "statistics": {
          "aweme_id": "7713603360540069133",
          "collect_count": 58979,
          "comment_count": 300,
          "digg_count": 100266,
          "download_count": 1472,
          "forward_count": 0,
          "lose_comment_count": 0,
          "lose_count": 0,
          "play_count": 1804076,
          "repost_count": 0,
          "share_count": 16226,
          "whatsapp_share_count": 625
        },
        "status": {
          "allow_comment": true,
          "allow_share": true,
          "aweme_id": "7713603360540069133",
          "download_status": 0,
          "in_reviewing": false,
          "is_delete": false,
          "is_prohibited": false,
          "private_status": 0,
          "review_result": {
            "review_status": 0
          },
          "reviewed": 1,
          "self_see": false,
          "violation_display_status": 2
        },
        "story_remix_info": {
          "is_support_remix": false
        },
        "suggest_words": {
          "feed_query_enable_videosug": false,
          "suggest_words": [
            {
              "hint_text": "Search · ",
              "qrec_virtual_enable": "",
              "scene": "feed_bar",
              "words": [
                {
                  "penetrate_info": "{\"words_type_to_dmp_list\":\"\",\"ecom_trigger_info\":\"\",\"sctr_score\":\"0.000142\",\"is_time_sensitive\":\"0\",\"predict_ctr_score\":0.006445355713367462,\"hot_level\":\"0\",...",
                  "rich_sug_info": {
                    "sug_icon_type": "",
                    "sug_icon_uri": "",
                    "sug_reason": "",
                    "sug_reason_type": ""
                  },
                  "word": "brown sugar shaken espresso recipe",
                  "word_id": "6636060058983316083",
                  "word_record": {
                    "is_personalized": false,
                    "qrec_json_info": "{\"is_four_vertical\":1,\"words_channel_source\":3}",
                    "words_label": "",
                    "words_lang": "en"
                  },
                  "words_type": ""
                }
              ]
            }
          ]
        },
        "support_danmaku": false,
        "survey_info": null,
        "tako_bubble_info": {
          "tako_bubble_enable": false
        },
        "text_extra": [
          {
            "end": 395,
            "hashtag_id": "1605577735356417",
            "hashtag_name": "coffeetok",
            "is_commerce": false,
            "start": 385,
            "tag_id": "260",
            "type": 1
          }
        ],
        "text_sticker_major_lang": "en",
        "title_language": "un",
        "tns_ue_feed_info": {
          "footnote": {
            "can_add_footnote": 0,
            "pending_count": 0
          }
        },
        "ttec_suggest_words": {
          "ttec_suggest_words": null
        },
        "tts_voice_ids": null,
        "ttt_product_recall_type": 3,
        "uniqid_position": null,
        "upvote_info": {
          "friends_recall_info": "{}",
          "repost_initiate_score": 0,
          "user_upvoted": false
        },
        "upvote_preload": {
          "need_pull_upvote_info": false
        },
        "url": "https://www.tiktok.com/@gobbleacoffee/video/7713603360540069133",
        "used_full_song": false,
        "user_digged": 0,
        "video": {
          "CoverTsp": 15.11975262131519,
          "ai_dynamic_cover": {
            "uri": "tos-useast5-p-0068-tx/o0JrLaaIvwkwiALidBBx3g4i1BUSMwODEE7XI",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/o0JrLaaIvwkwiALidBBx3g4i1BUSMwODEE7XI~tplv-tiktokx-dmt-logom:tos-useast5-i-0068-tx/o0AO0ZsXA5G..."
            ],
            "url_prefix": null
          },
          "ai_dynamic_cover_bak": {
            "uri": "tos-useast5-p-0068-tx/o0JrLaaIvwkwiALidBBx3g4i1BUSMwODEE7XI",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/o0JrLaaIvwkwiALidBBx3g4i1BUSMwODEE7XI~tplv-tiktokx-dmt-logom:tos-useast5-i-0068-tx/o0AO0ZsXA5G..."
            ],
            "url_prefix": null
          },
          "animated_cover": {
            "uri": "tos-useast5-p-0068-tx/o0JrLaaIvwkwiALidBBx3g4i1BUSMwODEE7XI",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/o0JrLaaIvwkwiALidBBx3g4i1BUSMwODEE7XI~tplv-tiktokx-dmt-logom:tos-useast5-i-0068-tx/o0AO0ZsXA5G..."
            ],
            "url_prefix": null
          },
          "big_thumbs": [],
          "bit_rate": [
            {
              "HDR_bit": "",
              "HDR_type": "",
              "bit_rate": 986208,
              "dub_infos": null,
              "fid_profile_labels": "{\"sr_sharpness_level\":\"8\",\"srqa3_0_ori\":\"50\",\"srqa3_0_srv1\":\"55\"}",
              "fps": 30,
              "gear_name": "adapt_lowest_1080_1",
              "is_bytevc1": 1,
              "play_addr": {
                "data_size": 2469713,
                "file_cs": "c:0-18322-8a30",
                "file_hash": "92e7596c1d22667b3222d70ed5e3e404",
                "height": 1920,
                "uri": "v12044gd0000dc63f2nog65hlt8gmni0",
                "url_key": "v12044gd0000dc63f2nog65hlt8gmni0_bytevc1_1080p_986208",
                "url_list": [
                  "https://v16m.tiktokcdn-us.com/758647467cc67556da5d09f0ce2c3ed0/6b1f614e/video/tos/useast5/tos-useast5-pve-0068-tx/owfKtvBYGWq2QAE71IWFXIQDCeEIGIjaejkAgH/?a=1..."
                ],
                "url_prefix": null,
                "width": 1080
              },
              "quality_type": 2,
              "video_extra": "{\"PktOffsetMap\":\"[{\\\"time\\\": 1, \\\"offset\\\": 254014}, {\\\"time\\\": 2, \\\"offset\\\": 352362}, {\\\"time\\\": 3, \\\"offset\\\": 494705}, {\\\"time\\\": 4, \\\"offset\\\": 627054},..."
            }
          ],
          "bit_rate_audio": [],
          "cdn_url_expired": 0,
          "cla_info": {
            "caption_infos": [
              {
                "caption_format": "webvtt",
                "caption_length": 272,
                "cla_subtitle_id": 7713603546003983000,
                "complaint_id": 7713603546003983000,
                "expire": 1799789038,
                "is_auto_generated": false,
                "is_original_caption": true,
                "lang": "eng-US",
                "language_code": "en",
                "language_id": 2,
                "source_tag": "",
                "sub_id": 889029630,
                "sub_version": "8",
                "subtitle_type": 8,
                "translation_type": 0,
                "translator_id": 0,
                "url": "https://v16-cla.tiktokcdn-us.com/21b030af70d0c64f1b3ddd89b1dba2d0/6b4699ee/video/tos/useast5/tos-useast5-v-0068-tx/4df0be65a3214acb8a0b718c519798f0/?a=1233&b...",
                "url_list": [
                  "https://v16-cla.tiktokcdn-us.com/21b030af70d0c64f1b3ddd89b1dba2d0/6b4699ee/video/tos/useast5/tos-useast5-v-0068-tx/4df0be65a3214acb8a0b718c519798f0/?a=1233&b..."
                ],
                "variant": "big_caption"
              }
            ],
            "captions_type": 1,
            "creator_edited_caption_id": 0,
            "duplicate_languages": [
              "en"
            ],
            "enable_auto_caption": 0,
            "has_original_audio": 1,
            "hide_original_caption": false,
            "is_author_dubbing_qualified": false,
            "no_caption_reason": 0,
            "no_caption_reason_v2": 0,
            "original_language_info": {
              "can_translate_realtime": false,
              "can_translate_realtime_skip_translation_lang_check": true,
              "first_subtitle_time": 725,
              "is_burnin_caption": true,
              "lang": "eng-US",
              "language_code": "en",
              "language_id": 2,
              "original_caption_type": 3
            },
            "show_asr_edit_guide_banner": false,
            "vertical_positions": null
          },
          "cover": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-p-0068-tx/oYAYPkO3giIa4OrMiaB14Uv3ZExwDwLEBiXIE",
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/oYAYPkO3giIa4OrMiaB14Uv3ZExwDwLEBiXIE~tplv-tiktokx-cropcenter:500:800.jpeg?biz_tag=musically_v..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "cover_is_custom": true,
          "cover_rgb": "A37867",
          "did_profile_labels": "",
          "download_addr": {
            "data_size": 3394370,
            "file_cs": "c:0-18146-d3ff",
            "height": 720,
            "uri": "v12044gd0000dc63f2nog65hlt8gmni0",
            "url_list": [
              "https://v16m.tiktokcdn-us.com/b3b13b23afb93d80bf1ddbdfa612a49c/6b1f614e/video/tos/useast5/tos-useast5-pve-0068-tx/oQrE4IUiav7EPB1LDi3iwAEXMxwQIgwzBOikG/?a=12..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "download_no_watermark_addr": {
            "data_size": 3750809,
            "file_cs": "c:0-18146-d3ff",
            "file_hash": "66264371b44b7e882dacc9d47e056bfa",
            "height": 1280,
            "uri": "v12044gd0000dc63f2nog65hlt8gmni0",
            "url_key": "v12044gd0000dc63f2nog65hlt8gmni0_h264_720p_1497777",
            "url_list": [
              "https://v16m.tiktokcdn-us.com/aa1881d083fdd1a547c2d4038b4d385b/6b1f614e/video/tos/useast5/tos-useast5-ve-0068c003-tx/oQXkwHx41bgEBir3hwiEE3viUOk4BLaQDMkIA/?a..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "duration": 20034,
          "dynamic_cover": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-p-0068-tx/oQIBwEv1k3UTXI4wCAI8iMkLEBarai7OgBMxi",
            "url_list": [
              "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/oQIBwEv1k3UTXI4wCAI8iMkLEBarai7OgBMxi~tplv-tiktokx-dmt-logom:tos-useast5-i-0068-tx/o0AO0ZsXA5G..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "has_watermark": true,
          "height": 1280,
          "is_bytevc1": 0,
          "is_callback": true,
          "meta": "{\"LoudnessRange\":\"7.8\",\"LoudnessRangeEnd\":\"-11.1\",\"LoudnessRangeStart\":\"-18.8\",\"MaximumMomentaryLoudness\":\"-8.9\",\"MaximumShortTermLoudness\":\"-10.6\",\"Version\"...",
          "misc_download_addrs": "{\"suffix_scene\":{\"uri\":\"v12044gd0000dc63f2nog65hlt8gmni0\",\"url_list\":[\"https://v16m.tiktokcdn-us.com/5ec422f35e1052c2388ce24138b02b28/6b1f614e/video/tos/usea...",
          "need_set_token": false,
          "origin_cover": {
            "data_size": 0,
            "height": 720,
            "uri": "tos-useast5-p-0068-tx/o0aBBIw0w1BwiagId3MrEgxkELOIAvi4vUXiH",
            "url_list": [
              "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/o0aBBIw0w1BwiagId3MrEgxkELOIAvi4vUXiH~tplv-tiktokx-shrink-aq:360:360:q75.heic?dr=11731&refresh..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "play_addr": {
            "data_size": 3750809,
            "file_cs": "c:0-18146-d3ff",
            "file_hash": "66264371b44b7e882dacc9d47e056bfa",
            "height": 1280,
            "uri": "v12044gd0000dc63f2nog65hlt8gmni0",
            "url_key": "v12044gd0000dc63f2nog65hlt8gmni0_h264_720p_1497777",
            "url_list": [
              "https://v16m.tiktokcdn-us.com/aa1881d083fdd1a547c2d4038b4d385b/6b1f614e/video/tos/useast5/tos-useast5-ve-0068c003-tx/oQXkwHx41bgEBir3hwiEE3viUOk4BLaQDMkIA/?a..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "play_addr_bytevc1": {
            "data_size": 1377247,
            "file_cs": "c:0-18323-5a67",
            "file_hash": "813b74b5f9e448d472403b14dcae6bcc",
            "height": 1024,
            "uri": "v12044gd0000dc63f2nog65hlt8gmni0",
            "url_key": "v12044gd0000dc63f2nog65hlt8gmni0_bytevc1_540p_549963",
            "url_list": [
              "https://v16m.tiktokcdn-us.com/59846d7997c4995f36ae88aebfb98170/6b1f614e/video/tos/useast5/tos-useast5-pve-0068-tx/oAEgBkCv3AQixEUEaiwDwBrNaUiILdB4XAF1n/?a=12..."
            ],
            "url_prefix": null,
            "width": 576
          },
          "play_addr_h264": {
            "data_size": 3750809,
            "file_cs": "c:0-18146-d3ff",
            "file_hash": "66264371b44b7e882dacc9d47e056bfa",
            "height": 1280,
            "uri": "v12044gd0000dc63f2nog65hlt8gmni0",
            "url_key": "v12044gd0000dc63f2nog65hlt8gmni0_h264_720p_1497777",
            "url_list": [
              "https://v16m.tiktokcdn-us.com/aa1881d083fdd1a547c2d4038b4d385b/6b1f614e/video/tos/useast5/tos-useast5-ve-0068c003-tx/oQXkwHx41bgEBir3hwiEE3viUOk4BLaQDMkIA/?a..."
            ],
            "url_prefix": null,
            "width": 720
          },
          "ratio": "720p",
          "source_HDR_type": 1,
          "tags": null,
          "vid_profile_labels": "{\"loudness_offset\":\"-100\",\"rec_audio_effect\":\"1\"}",
          "width": 720
        },
        "video_control": {
          "allow_download": false,
          "allow_duet": true,
          "allow_dynamic_wallpaper": true,
          "allow_music": true,
          "allow_react": true,
          "allow_stitch": true,
          "draft_progress_bar": 1,
          "prevent_download_type": 2,
          "share_type": 0,
          "show_progress_bar": 1,
          "timer_status": 1
        },
        "video_labels": [],
        "video_text": [],
        "visual_search_info": {
          "api_control_info": "{}",
          "author_visual_search_enable": 1,
          "ecom_nocart_entrance_enable_type": -19,
          "enable_pre_upload_image_type": -1,
          "fallback_vtag_enable": false,
          "fallback_vtag_enable_type": -19,
          "fallback_vtag_info": {},
          "intent": 151669,
          "long_press_entrance_enable": false,
          "long_press_entrance_enable_type": -19,
          "screenshot_entrance_enable": -19,
          "visual_search_intent_level": 0,
          "visual_search_record": {
            "intent_v1_category": 151669,
            "item_extra_flags": "[\"#biz_is_ttt_product_recall_type\"]"
          },
          "vtag_enable": false,
          "vtag_enable_type": -19
        },
        "voice_filter_ids": null,
        "with_promotional_music": false,
        "without_watermark": false
      }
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
Machine-readable: [`catalog/models/scrapecreators/tiktok-search-videos.json`](../../../catalog/models/scrapecreators/tiktok-search-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-search-videos
