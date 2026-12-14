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

One object. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or TikToks. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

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
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_toke..."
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
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=9608&refresh_to..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_medium": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "create_time": 1784664544,
        "dmv_auto_show": false,
        "duration": 25,
        "duration_high_precision": {
          "audition_duration_precision": 25.208124,
          "duration_precision": 25.208124,
          "shoot_duration_precision": 25.208124,
          "video_duration_precision": 25.208124
        },
        "external_song_info": [],
        "extra": "{\"aed_music_dur\":2,\"amplitude_peak\":0,\"beats\":{},\"can_read\":true,\"can_reuse\":true,\"erase_type\":0,\"erase_uid\":0,\"extract_item_id\":7665075736742530317,\"from_us...",
        "has_commerce_right": true,
        "has_commerce_right_strict": true,
        "has_human_voice": true,
        "id": 7665075815390645000,
        "id_str": "7665075815390645006",
        "is_audio_url_with_cookie": false,
        "is_author_artist": false,
        "is_commerce_music": true,
        "is_commerce_music_strict": true,
        "is_matched_metadata": false,
        "is_original": false,
        "is_original_sound": true,
        "is_pgc": false,
        "is_play_music": false,
        "is_shooting_allow": true,
        "log_extra": "{\"meta_song_matched_type\":\"not_found\",\"ttm_matched_type\":\"\",\"ttm_track_id\":\"\",\"matched_meta_song_id\":\"\",\"vid\":\"\",\"owner_id\":\"\"}",
        "lyric_short_position": null,
        "meme_song_info": {},
        "mid": "7665075815390645006",
        "multi_bit_rate_play_info": null,
        "music_group_use_count": 0,
        "music_ugid": 7665075815390645000,
        "music_ugid_use_count": 0,
        "mute_share": false,
        "offline_desc": "",
        "owner_handle": "nasa",
        "owner_id": "7664638705177150477",
        "owner_nickname": "NASA",
        "play_url": {
          "height": 720,
          "uri": "https://sf16-music.tiktokcdn-eu.com/obj/ies-music-ttp-dup-us/7667642939061570318.mp3",
          "url_list": [
            "https://sf16-music.tiktokcdn-eu.com/obj/ies-music-ttp-dup-us/7667642939061570318.mp3"
          ],
          "url_prefix": null,
          "width": 720
        },
        "position": null,
        "prevent_download": false,
        "preview_end_time": 0,
        "preview_start_time": 0,
        "recommend_status": 100,
        "search_highlight": null,
        "sec_uid": "MS4wLjABAAAAU9BRVzC8oCaegVnia8IbqWhPb_-dbU7s00Y3wS1_Nx8g5RUaYvyXrpejgjdxTwd6",
        "shoot_duration": 25,
        "source_platform": 72,
        "status": 1,
        "strong_beat_url": {
          "height": 720,
          "uri": "https://sf16-music.tiktokcdn-eu.com/obj/tiktok-obj/pattern/b4356a72fce3b860e2d76c875520f7b2.json",
          "url_list": [
            "https://sf16-music.tiktokcdn-eu.com/obj/tiktok-obj/pattern/b4356a72fce3b860e2d76c875520f7b2.json"
          ],
          "url_prefix": null,
          "width": 720
        },
        "tag_list": null,
        "tag_list_v2": null,
        "title": "original sound - nasa",
        "tt_to_dsp_song_infos": null,
        "uncert_artists": null,
        "user_count": 0,
        "video_duration": 25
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
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:168:168:q70.heic?dr=9604&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_300x300": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:300:300:q70.heic?dr=9605&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_larger": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=9608&refresh_to..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_medium": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_toke..."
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
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_toke..."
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
        "can_set_geofencing": null,
        "cha_list": null,
        "comment_filter_status": 0,
        "comment_setting": 0,
        "commerce_user_level": 0,
        "cover_url": [],
        "create_time": 0,
        "custom_verify": "",
        "cv_level": "",
        "download_prompt_ts": 0,
        "download_setting": 0,
        "duet_setting": 0,
        "enabled_filter_all_comments": false,
        "enterprise_verify_reason": "institution account",
        "events": null,
        "fake_data_info": {},
        "favoriting_count": 376,
        "fb_expire_time": 0,
        "follow_status": 0,
        "follower_count": 2647387,
        "follower_status": 0,
        "followers_detail": null,
        "following_count": 23,
        "friends_status": 0,
        "geofencing": null,
        "google_account": "",
        "has_email": false,
        "has_facebook_token": false,
        "has_insights": false,
        "has_orders": false,
        "has_twitter_token": false,
        "has_youtube_token": false,
        "hide_search": false,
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
        "is_phone_binded": false,
        "is_star": false,
        "item_list": null,
        "language": "en",
        "live_agreement": 0,
        "live_commerce": false,
        "live_verify": 0,
        "mention_status": 1,
        "mutual_relation_avatars": null,
        "need_points": null,
        "need_recommend": 0,
        "nickname": "NASA",
        "original_musician": {
          "digg_count": 0,
          "music_count": 0,
          "music_used_count": 0,
          "new_release_clip_ids": null
        },
        "platform_sync_info": null,
        "prevent_download": false,
        "react_setting": 0,
        "relative_users": null,
        "reply_with_video_flag": 4,
        "room_id": 0,
        "search_highlight": null,
        "sec_uid": "MS4wLjABAAAAU9BRVzC8oCaegVnia8IbqWhPb_-dbU7s00Y3wS1_Nx8g5RUaYvyXrpejgjdxTwd6",
        "secret": 0,
        "share_info": {
          "now_invitation_card_image_urls": null,
          "share_desc": "",
          "share_desc_info": "",
          "share_qrcode_url": {
            "height": 720,
            "uri": "",
            "url_list": [],
            "url_prefix": null,
            "width": 720
          },
          "share_title": "",
          "share_title_myself": "",
          "share_title_other": "",
          "share_url": ""
        },
        "share_qrcode_uri": "",
        "shield_comment_notice": 0,
        "shield_digg_notice": 0,
        "shield_edit_field_info": null,
        "shield_follow_notice": 0,
        "short_id": "0",
        "show_image_bubble": false,
        "signature": "Making the seemingly impossible, possible.✨",
        "special_account": {
          "special_account_list": null
        },
        "special_lock": 1,
        "status": 1,
        "stitch_setting": 0,
        "total_favorited": 13206985,
        "tw_expire_time": 0,
        "twitter_id": "",
        "twitter_name": "",
        "type_label": null,
        "uid": "7664638705177150477",
        "unique_id": "nasa",
        "unique_id_modify_time": 1797197015,
        "user_canceled": false,
        "user_mode": 1,
        "user_now_pack_info": {},
        "user_period": 0,
        "user_profile_guide": null,
        "user_rate": 1,
        "user_spark_info": {},
        "user_tags": null,
        "verification_type": 1,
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
        "with_shop_entry": false,
        "youtube_channel_id": "",
        "youtube_channel_title": "",
        "youtube_expire_time": 0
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
      },
      "cha_list": null,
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
          "preds": "{\"item_post_comment\":0.0020499115224689238}",
          "type": -1
        },
        "quick_comment": {
          "enabled": false,
          "rec_level": 0
        },
        "quick_comment_emoji_recommend_list": null,
        "social_quick_comment": {
          "enabled": false,
          "rec_metrics": {
            "non_social_enabled": "false",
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
        "adv_promotable": false,
        "auction_ad_invited": false,
        "branded_content_type": 0,
        "is_diversion_ad": 0,
        "organic_log_extra": "{\"req_id\":\"20261213212334C3B3CAFB6D9EEB4797BC\"}",
        "with_comment_filter_words": false
      },
      "content_desc": "",
      "content_desc_extra": [],
      "content_level": 0,
      "content_model": {
        "custom_biz": {
          "aweme_trace": "20261213212334C3B3CAFB6D9EEB4797BC",
          "high_quality_boost_info": {
            "description": "",
            "is_high_quality_post": false,
            "link": ""
          },
          "high_quality_boost_info_v2": {}
        },
        "standard_biz": {
          "ai_comment_photo": {
            "enable_comment": false
          },
          "creator_analytics": {
            "creator_analytics_entrance_status": 1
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
            "conclu_calculated_time": 1797197015141,
            "conclu_lifecycle_reason": 1101,
            "conclu_lifecycle_status": 1100,
            "conclu_refine_reason": 1101,
            "display_penalty_type": 0,
            "display_policy": 0,
            "display_ui_type": 0,
            "ec_global_verdict": 1,
            "is_visitor_owner": false,
            "libra_flags": 1,
            "reviewed": 1,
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
      "create_time": 1784664542,
      "create_time_utc": "2026-07-21T20:09:02.000Z",
      "creation_info": {
        "creation_used_functions": [
          "select_music"
        ]
      },
      "creator_ai_comment": {
        "eligible_video": false,
        "has_ai_topic": false,
        "not_eligible_reason": 213
      },
      "desc": "Something big just landed on TikTok.",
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
      "group_id": "7665075736742530317",
      "group_id_list": {
        "GroupdIdList0": null,
        "GroupdIdList1": [
          7665075736742530000
        ]
      },
      "has_danmaku": false,
      "has_promote_entry": 1,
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
          "status": 0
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
      "interaction_stickers": null,
      "is_ad": false,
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
      "is_text_sticker_translatable": false,
      "is_title_translatable": false,
      "is_top": 1,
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
          "https://p16-common.tiktokcdn-eu.com/tiktok-obj/1598708589477025.PNG~tplv-tiktokx-origin.image?dr=10423&t=4d5b0474&ps=933b5bde&shp=d05b14bd&shcp=34ff8df6&idc=..."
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
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "avatar_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_toke..."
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
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:1080:1080:q70.heic?dr=9608&refresh_to..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_medium": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:720:720:q70.heic?dr=9607&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_thumb": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-maliva-avt-0068/e5143212a59c09a008bf50f487d54d1f~tplv-tiktokx-cropcenter-q:100:100:q70.heic?dr=9606&refresh_toke..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "create_time": 1784664544,
        "dmv_auto_show": false,
        "duration": 25,
        "duration_high_precision": {
          "audition_duration_precision": 25.208124,
          "duration_precision": 25.208124,
          "shoot_duration_precision": 25.208124,
          "video_duration_precision": 25.208124
        },
        "external_song_info": [],
        "extra": "{\"aed_music_dur\":2,\"amplitude_peak\":0,\"beats\":{},\"can_read\":true,\"can_reuse\":true,\"erase_type\":0,\"erase_uid\":0,\"extract_item_id\":7665075736742530317,\"from_us...",
        "has_commerce_right": true,
        "has_commerce_right_strict": true,
        "has_human_voice": true,
        "id": 7665075815390645000,
        "id_str": "7665075815390645006",
        "is_audio_url_with_cookie": false,
        "is_author_artist": false,
        "is_commerce_music": true,
        "is_commerce_music_strict": true,
        "is_matched_metadata": false,
        "is_original": false,
        "is_original_sound": true,
        "is_pgc": false,
        "is_play_music": false,
        "is_shooting_allow": true,
        "log_extra": "{\"meta_song_matched_type\":\"not_found\",\"ttm_matched_type\":\"\",\"ttm_track_id\":\"\",\"matched_meta_song_id\":\"\",\"vid\":\"\",\"owner_id\":\"\"}",
        "lyric_short_position": null,
        "meme_song_info": {},
        "mid": "7665075815390645006",
        "multi_bit_rate_play_info": null,
        "music_group_use_count": 0,
        "music_ugid": 7665075815390645000,
        "music_ugid_use_count": 0,
        "mute_share": false,
        "mute_type": 0,
        "offline_desc": "",
        "owner_handle": "nasa",
        "owner_id": "7664638705177150477",
        "owner_nickname": "NASA",
        "play_url": {
          "height": 720,
          "uri": "https://sf16-music.tiktokcdn-eu.com/obj/ies-music-ttp-dup-us/7667642939061570318.mp3",
          "url_list": [
            "https://sf16-music.tiktokcdn-eu.com/obj/ies-music-ttp-dup-us/7667642939061570318.mp3"
          ],
          "url_prefix": null,
          "width": 720
        },
        "position": null,
        "prevent_download": false,
        "preview_end_time": 0,
        "preview_start_time": 0,
        "recommend_status": 100,
        "search_highlight": null,
        "sec_uid": "MS4wLjABAAAAU9BRVzC8oCaegVnia8IbqWhPb_-dbU7s00Y3wS1_Nx8g5RUaYvyXrpejgjdxTwd6",
        "shoot_duration": 25,
        "source_platform": 72,
        "status": 1,
        "strong_beat_url": {
          "height": 720,
          "uri": "https://sf16-music.tiktokcdn-eu.com/obj/tiktok-obj/pattern/b4356a72fce3b860e2d76c875520f7b2.json",
          "url_list": [
            "https://sf16-music.tiktokcdn-eu.com/obj/tiktok-obj/pattern/b4356a72fce3b860e2d76c875520f7b2.json"
          ],
          "url_prefix": null,
          "width": 720
        },
        "tag_list": null,
        "tag_list_v2": null,
        "title": "original sound - nasa",
        "tt_to_dsp_song_infos": null,
        "uncert_artists": null,
        "user_count": 0,
        "video_duration": 25
      },
      "music_begin_time_in_ms": 0,
      "music_end_time_in_ms": 25166,
      "music_selected_from": "original",
      "music_title_style": 1,
      "music_volume": "0.000000",
      "need_trim_step": false,
      "need_vs_entry": false,
      "nickname_position": null,
      "no_selected_music": false,
      "operator_boost_info": null,
      "origin_comment_ids": null,
      "origin_volume": "50.000000",
      "original_client_text": {
        "markup_text": "Something big just landed on TikTok.",
        "text_extra": null
      },
      "paid_content_info": {
        "category": 0,
        "episode_num": 0,
        "is_paid_collection_intro": false,
        "paid_collection_id": 0,
        "should_show_series_purchase_label": false
      },
      "picked_users": [],
      "playlist_blocked": false,
      "poi_re_tag_signal": 0,
      "position": null,
      "prevent_download": false,
      "products_info": null,
      "promote": {
        "extra": "{\"is_self_post\":false,\"page_source\":\"publish\",\"share_panel_icon_text_key\":\"\",\"store_country_code\":\"NL\",\"traffic_level\":0}",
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
      "promote_toast": "",
      "promote_toast_key": "",
      "question_list": null,
      "quick_reply_emojis": [
        "😍"
      ],
      "rate": 12,
      "reference_tts_voice_ids": null,
      "reference_voice_filter_ids": null,
      "region": "US",
      "right_products": null,
      "risk_infos": {
        "content": "",
        "risk_sink": false,
        "type": 0,
        "vote": false,
        "warn": false
      },
      "search_highlight": null,
      "share_info": {
        "bool_persist": 0,
        "now_invitation_card_image_urls": null,
        "share_desc": "Check out NASA's video! #TikTok",
        "share_desc_info": "TikTok: Make Every Second CountCheck out NASA’s video! #TikTok > ",
        "share_link_desc": "",
        "share_quote": "",
        "share_signature_desc": "",
        "share_signature_url": "",
        "share_title": "Check out NASA’s video! #TikTok > ",
        "share_title_myself": "",
        "share_title_other": "",
        "share_url": "https://www.tiktok.com/@nasa/video/7665075736742530317?_r=1&u_code=elf9i9fdk3d25h&preview_pb=0&sharer_language=en&_d=elgm4chgd104ga&share_item_id=76650757367...",
        "whatsapp_desc": "Download TikTok and watch more fun videos:"
      },
      "share_url": "https://www.tiktok.com/@nasa/video/7665075736742530317?_r=1&u_code=elf9i9fdk3d25h&preview_pb=0&sharer_language=en&_d=elgm4chgd104ga&share_item_id=76650757367...",
      "shoot_tab_name": "upload",
      "shop_product_url": null,
      "smart_search_info": {
        "ai_overview_intent_type": 0,
        "ask_tako_intent_type": 0,
        "find_similar_intent_type": 0,
        "related_videos_intent_type": 0,
        "title_smart_search_panel_type": 0
      },
      "social_interaction_blob": {
        "auxiliary_model_content": "ChIKBPCfmI0KBPCfmIIKBPCfmLMaBAoAEgA="
      },
      "solaria_profile": {
        "profile": "{\"PACK_VOD:audio_effect_info_ios\":\"{\\\"5\\\": 4.50118537434449, \\\"1\\\": 4.501182865619062, \\\"0\\\": 4.50116122625175}\",\"PACK_VOD:audio_loudness_info_android\":\"{\\\"1..."
      },
      "sort_label": "",
      "standard_component_info": {
        "button": {
          "buttons": [
            {
              "key": {
                "component_key": "bottom_button_quick_external_share"
              },
              "signal": {
                "auto_display": true,
                "code": -1,
                "releasable": true
              },
              "ui": {
                "template": {
                  "actions": [
                    {
                      "events": [
                        {
                          "type": "bottom_button_quick_external_share_expose"
                        }
                      ],
                      "key": "exposure_action"
                    }
                  ],
                  "fields": "{\"buttons\":{\"button1\":{\"text\":\"quick_external_share\",\"variant\":\"secondary\",\"action_key\":\"click_button1\"}}}",
                  "type": 1
                },
                "ui_type": 2
              }
            }
          ],
          "enable_standard_button": true
        }
      },
      "statistics": {
        "aweme_id": "7665075736742530317",
        "collect_count": 10669,
        "comment_count": 6756,
        "digg_count": 144768,
        "download_count": 597,
        "forward_count": 0,
        "lose_comment_count": 0,
        "lose_count": 0,
        "play_count": 3295752,
        "repost_count": 0,
        "share_count": 3835,
        "whatsapp_share_count": 55
      },
      "status": {
        "allow_comment": true,
        "allow_share": true,
        "aweme_id": "7665075736742530317",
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
      "support_danmaku": false,
      "survey_info": null,
      "tako_bubble_info": {
        "tako_bubble_enable": false
      },
      "text_extra": [],
      "text_sticker_major_lang": "un",
      "title_language": "un",
      "ttec_suggest_words": {
        "ttec_suggest_words": null
      },
      "tts_voice_ids": null,
      "ttt_product_recall_type": -2,
      "uniqid_position": null,
      "upvote_info": {
        "friends_recall_info": "{}",
        "repost_initiate_score": 0,
        "user_upvoted": false
      },
      "upvote_preload": {
        "need_pull_upvote_info": false
      },
      "url": "https://www.tiktok.com/@nasa/video/7665075736742530317",
      "used_full_song": false,
      "user_digged": 0,
      "video": {
        "CoverTsp": 18.74659814285715,
        "ai_dynamic_cover": {
          "uri": "tos-useast5-p-0068-tx/oME7OZ4ejUIyFkHXCrGfZOL6EeFvAA2gCDougI",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/oME7OZ4ejUIyFkHXCrGfZOL6EeFvAA2gCDougI~tplv-tiktokx-origin.image?dr=9229&refresh_token=v3_8ad1..."
          ],
          "url_prefix": null
        },
        "ai_dynamic_cover_bak": {
          "uri": "tos-useast5-p-0068-tx/oME7OZ4ejUIyFkHXCrGfZOL6EeFvAA2gCDougI",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/oME7OZ4ejUIyFkHXCrGfZOL6EeFvAA2gCDougI~tplv-tiktokx-origin.image?dr=9229&refresh_token=v3_8ad1..."
          ],
          "url_prefix": null
        },
        "animated_cover": {
          "uri": "tos-useast5-p-0068-tx/oME7OZ4ejUIyFkHXCrGfZOL6EeFvAA2gCDougI",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/oME7OZ4ejUIyFkHXCrGfZOL6EeFvAA2gCDougI~tplv-tiktokx-origin.image?dr=9229&refresh_token=v3_8ad1..."
          ],
          "url_prefix": null
        },
        "big_thumbs": [],
        "bit_rate": [
          {
            "HDR_bit": "",
            "HDR_type": "",
            "bit_rate": 559875,
            "dub_infos": null,
            "fid_profile_labels": "{\"sr_sharpness_level\":\"8\"}",
            "fps": 24,
            "gear_name": "adapt_lower_720_1",
            "is_bytevc1": 1,
            "play_addr": {
              "data_size": 1761577,
              "file_cs": "c:0-17103-5fce",
              "file_hash": "2910d7821dc1625054ee17f9ea937211",
              "height": 1280,
              "uri": "v12044gd0000d9ft3j7og65tg8tbcuv0",
              "url_key": "v12044gd0000d9ft3j7og65tg8tbcuv0_bytevc1_720p_559875",
              "url_list": [
                "https://v45.tiktokcdn-eu.com/d23513b69661dcd51658d0733275787a/6b205e70/video/tos/alisg/tos-alisg-ve-37c799-sg/oAwEsDFX9QDpM7gAH8XgfHEBqnIzRPVDSDp9fB/?a=1233&..."
              ],
              "url_prefix": null,
              "width": 720
            },
            "quality_type": 14,
            "video_extra": "{\"PktOffsetMap\":\"[{\\\"time\\\": 1, \\\"offset\\\": 124704}, {\\\"time\\\": 2, \\\"offset\\\": 210903}, {\\\"time\\\": 3, \\\"offset\\\": 246790}, {\\\"time\\\": 4, \\\"offset\\\": 355676},..."
          }
        ],
        "bit_rate_audio": [],
        "cdn_url_expired": 0,
        "cla_info": {
          "caption_infos": null,
          "captions_type": 0,
          "creator_edited_caption_id": 0,
          "enable_auto_caption": 0,
          "has_original_audio": 0,
          "hide_original_caption": false,
          "is_author_dubbing_qualified": false,
          "no_caption_reason": 3,
          "no_caption_reason_v2": 3,
          "show_asr_edit_guide_banner": false,
          "vertical_positions": null
        },
        "cover": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-useast5-p-0068-tx/oAUhkWfCZC7g6ALj2HZgOeELFvIrALeFYOoGI4",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/oAUhkWfCZC7g6ALj2HZgOeELFvIrALeFYOoGI4~tplv-tiktokx-cropcenter-q:300:400:q70.heic?dr=9232&refr..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "cover_is_custom": true,
        "cover_rgb": "9E8F8C",
        "did_profile_labels": "",
        "download_addr": {
          "data_size": 3152325,
          "file_cs": "c:0-16404-47cb",
          "height": 720,
          "uri": "v12044gd0000d9ft3j7og65tg8tbcuv0",
          "url_list": [
            "https://v45.tiktokcdn-eu.com/1cdccdeda6570cc8d06660a720088f3d/6b205e70/video/tos/alisg/tos-alisg-ve-37c799-sg/osBro6wCGRle4f2OAZLAktjZ7CeGUMHgISAOIv/?a=1233&..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "download_no_watermark_addr": {
          "data_size": 3356735,
          "file_cs": "c:0-16404-47cb",
          "file_hash": "ee8cdaf1d86d142435aaa29bb0b72f76",
          "height": 1280,
          "uri": "v12044gd0000d9ft3j7og65tg8tbcuv0",
          "url_key": "v12044gd0000d9ft3j7og65tg8tbcuv0_h264_720p_1066942",
          "url_list": [
            "https://v45.tiktokcdn-eu.com/41e5e10ef0f04c907035e7277ae43813/6b205e70/video/tos/alisg/tos-alisg-ve-37c799-sg/okRjOkUA6WdCIZ4fGHgZ7vLlpMACrAe2IoIzOf/?a=1233&..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "duration": 25169,
        "dynamic_cover": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-useast5-p-0068-tx/ogCUKkOrAAd2Hj0YAgL4vokGZeO7Ze6IHICFfg",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/ogCUKkOrAAd2Hj0YAgL4vokGZeO7Ze6IHICFfg~tplv-tiktokx-origin.image?dr=9229&refresh_token=v3_ff44..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "has_watermark": true,
        "height": 1280,
        "is_bytevc1": 0,
        "is_callback": true,
        "meta": "{\"LoudnessRange\":\"7\",\"LoudnessRangeEnd\":\"-19\",\"LoudnessRangeStart\":\"-26\",\"MaximumMomentaryLoudness\":\"-17.9\",\"MaximumShortTermLoudness\":\"-18.9\",\"Version\":\"2\",...",
        "misc_download_addrs": {},
        "need_set_token": false,
        "origin_cover": {
          "data_size": 0,
          "height": 720,
          "uri": "tos-useast5-p-0068-tx/o0HdfAsh9SB9VEQqqXFfDBgq90rHH8QBRvD7EM",
          "url_list": [
            "https://p16-common-sign.tiktokcdn-eu.com/tos-useast5-p-0068-tx/o0HdfAsh9SB9VEQqqXFfDBgq90rHH8QBRvD7EM~tplv-tiktokx-shrink-aq:360:360:q75.heic?dr=13023&refres..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "play_addr": {
          "data_size": 3356735,
          "file_cs": "c:0-16404-47cb",
          "file_hash": "ee8cdaf1d86d142435aaa29bb0b72f76",
          "height": 1280,
          "uri": "v12044gd0000d9ft3j7og65tg8tbcuv0",
          "url_key": "v12044gd0000d9ft3j7og65tg8tbcuv0_h264_720p_1066942",
          "url_list": [
            "https://v45.tiktokcdn-eu.com/41e5e10ef0f04c907035e7277ae43813/6b205e70/video/tos/alisg/tos-alisg-ve-37c799-sg/okRjOkUA6WdCIZ4fGHgZ7vLlpMACrAe2IoIzOf/?a=1233&..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "play_addr_bytevc1": {
          "data_size": 1376045,
          "file_cs": "c:0-17103-f94a",
          "file_hash": "0e3414c04624888c461c5454ddf3adfe",
          "height": 1024,
          "uri": "v12044gd0000d9ft3j7og65tg8tbcuv0",
          "url_key": "v12044gd0000d9ft3j7og65tg8tbcuv0_bytevc1_540p_437342",
          "url_list": [
            "https://v45.tiktokcdn-eu.com/5cf923a3cb2750d1ee832781bd88c056/6b205e70/video/tos/alisg/tos-alisg-ve-37c799-sg/oICfAf7vmL3FCI6AgUIG2Ve4RPDKAOrOHkPZZj/?a=1233&..."
          ],
          "url_prefix": null,
          "width": 576
        },
        "play_addr_h264": {
          "data_size": 3356735,
          "file_cs": "c:0-16404-47cb",
          "file_hash": "ee8cdaf1d86d142435aaa29bb0b72f76",
          "height": 1280,
          "uri": "v12044gd0000d9ft3j7og65tg8tbcuv0",
          "url_key": "v12044gd0000d9ft3j7og65tg8tbcuv0_h264_720p_1066942",
          "url_list": [
            "https://v45.tiktokcdn-eu.com/41e5e10ef0f04c907035e7277ae43813/6b205e70/video/tos/alisg/tos-alisg-ve-37c799-sg/okRjOkUA6WdCIZ4fGHgZ7vLlpMACrAe2IoIzOf/?a=1233&..."
          ],
          "url_prefix": null,
          "width": 720
        },
        "ratio": "720p",
        "source_HDR_type": 0,
        "tags": null,
        "vid_profile_labels": "{\"tier3\":\"10094\",\"rec_audio_effect\":\"5\"}",
        "width": 720
      },
      "video_control": {
        "allow_download": true,
        "allow_duet": true,
        "allow_dynamic_wallpaper": true,
        "allow_music": true,
        "allow_react": true,
        "allow_stitch": true,
        "draft_progress_bar": 1,
        "prevent_download_type": 0,
        "share_type": 1,
        "show_progress_bar": 1,
        "timer_status": 1
      },
      "video_labels": [],
      "video_text": [],
      "visual_search_info": {
        "enable_pre_upload_image_type": 0,
        "fallback_vtag_enable": false,
        "fallback_vtag_enable_type": 0,
        "long_press_entrance_enable": false,
        "long_press_entrance_enable_type": 0,
        "screenshot_entrance_enable": 0,
        "visual_search_intent_level": 0,
        "vtag_enable": false,
        "vtag_enable_type": 0
      },
      "voice_filter_ids": null,
      "with_promotional_music": false,
      "without_watermark": false
    }
  ],
  "has_more": 1,
  "max_cursor": 1794254587637,
  "status_code": 0,
  "success": true
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-user-videos.json`](../../../catalog/models/scrapecreators/tiktok-user-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-user-videos
