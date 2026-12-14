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

A list under items, one row per item. The response also carries success, max_id. Pass back as max_id for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Returns a paginated list of a user's public Instagram reels (short-form videos). 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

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
            "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/694288695_18070922726665630_4799108392660214100_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3R...",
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
            {
              "data": "author_id:50101577629",
              "demotion_control": {
                "confirmation_body": "We won't suggest posts from astro_anil.",
                "confirmation_icon": "eye-off-pano",
                "confirmation_style": "bottomsheet",
                "confirmation_title": "",
                "undo_style": "inline"
              },
              "id": "dislike_author",
              "show_icon": true,
              "style": null,
              "subtitle": null,
              "text": "Don't suggest posts from astro_anil"
            }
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
            "audio_reattribution_info": {
              "should_allow_restore": false
            }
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
          "is_shared_to_fb": false,
          "mashup_info": {
            "can_toggle_mashups_allowed": false,
            "formatted_mashups_count": null,
            "has_been_mashed_up": false,
            "has_nonmimicable_additional_audio": true,
            "is_creator_requesting_mashup": false,
            "is_light_weight_check": true,
            "is_light_weight_reuse_allowed_check": false,
            "is_pivot_page_available": false,
            "is_reuse_allowed": false,
            "mashup_type": null,
            "mashups_allowed": false,
            "mashups_allowed_for_carousel": false,
            "non_privacy_filtered_mashups_media_count": 0,
            "original_media": null,
            "privacy_filtered_mashups_media_count": null
          },
          "may_have_template_info": null,
          "merchandising_pill_info": null,
          "music_canonical_id": "18661675822024746",
          "music_info": null,
          "nux_info": null,
          "original_sound_info": {
            "allow_creator_to_rename": false,
            "attributed_custom_audio_asset_id": null,
            "audio_asset_id": 41322537234011360,
            "audio_asset_start_time_in_ms": null,
            "audio_filter_infos": [],
            "audio_parts": [
              {
                "audio_asset_id": "991744261019984",
                "audio_cluster_id": "648282025672182",
                "audio_start_time_in_ms": 25500,
                "audio_type": "licensed_music",
                "derived_content_start_time_in_composition_in_ms": 0,
                "display_artist": "Kanye West",
                "display_title": "All Of The Lights (Album Version (Edited))",
                "duration_in_ms": 30186,
                "ig_artist": {
                  "full_name": "Ye",
                  "id": "3949224551",
                  "is_private": false,
                  "is_verified": true,
                  "pk": 3949224551,
                  "pk_id": "3949224551",
                  "profile_pic_id": "3559700844402622101_3949224551",
                  "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/475937011_1155886655882367_250885280620393838_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZy...",
                  "strong_id__": "3949224551",
                  "username": "ye"
                },
                "is_bookmarked": false,
                "is_eligible_for_audio_effects": false,
                "is_explicit": false,
                "music_canonical_id": "18155092441032615",
                "parent_start_time_in_ms": 0,
                "should_mute_audio": false,
                "thumbnail_uri": "https://scontent-iad3-1.cdninstagram.com/v/t39.30808-6/426144843_1507376683162486_3340682724114639228_n.jpg?stp=dst-jpg_s168x128_tt6&_nc_cat=1&ccb=7-5&_nc_si..."
              }
            ],
            "audio_parts_by_filter": [
              {
                "audio_asset_id": "991744261019984",
                "audio_cluster_id": "648282025672182",
                "audio_start_time_in_ms": 25500,
                "audio_type": "licensed_music",
                "derived_content_start_time_in_composition_in_ms": 0,
                "display_artist": "Kanye West",
                "display_title": "All Of The Lights (Album Version (Edited))",
                "duration_in_ms": 30186,
                "ig_artist": {
                  "full_name": "Ye",
                  "id": "3949224551",
                  "is_private": false,
                  "is_verified": true,
                  "pk": 3949224551,
                  "pk_id": "3949224551",
                  "profile_pic_id": "3559700844402622101_3949224551",
                  "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/475937011_1155886655882367_250885280620393838_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZy...",
                  "strong_id__": "3949224551",
                  "username": "ye"
                },
                "is_bookmarked": false,
                "is_eligible_for_audio_effects": false,
                "is_explicit": false,
                "music_canonical_id": "18155092441032615",
                "parent_start_time_in_ms": 0,
                "should_mute_audio": false,
                "thumbnail_uri": "https://scontent-iad3-1.cdninstagram.com/v/t39.30808-6/426144843_1507376683162486_3340682724114639228_n.jpg?stp=dst-jpg_s168x128_tt6&_nc_cat=1&ccb=7-5&_nc_si..."
              }
            ],
            "can_remix_be_shared_to_fb": false,
            "can_remix_be_shared_to_fb_expansion": false,
            "consumption_info": {
              "display_labels": null,
              "display_labels_with_translations": null,
              "display_media_id": null,
              "inline_audio_label": null,
              "is_bookmarked": false,
              "is_trending_in_clips": false,
              "should_mute_audio_reason": "",
              "should_mute_audio_reason_type": null,
              "user_notes": null
            },
            "dash_manifest": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<MPD xmlns=\"urn:mpeg:dash:schema:mpd:2011\" xmlns:xsi=\"http://www.w3.org/2001/XMLSchema-instance\" xsi:schemaLocation=\"u...",
            "derived_content_start_time_in_composition_in_ms": null,
            "duration_in_ms": 46000,
            "fb_downstream_use_xpost_metadata": {
              "downstream_use_xpost_deny_reason": "NONE"
            },
            "formatted_clips_media_count": null,
            "hide_remixing": true,
            "ig_artist": {
              "full_name": "Anil | Astronaut Space Doctor",
              "id": "50101577629",
              "is_private": false,
              "is_verified": true,
              "pk": 50101577629,
              "pk_id": "50101577629",
              "profile_pic_id": "3892672251128843704_50101577629",
              "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/694288695_18070922726665630_4799108392660214100_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3R...",
              "strong_id__": "50101577629",
              "username": "astro_anil"
            },
            "is_audio_automatically_attributed": false,
            "is_eligible_for_audio_effects": false,
            "is_eligible_for_vinyl_sticker": true,
            "is_explicit": false,
            "is_original_audio_download_eligible": false,
            "is_reuse_disabled": false,
            "is_xpost_from_fb": false,
            "music_canonical_id": null,
            "oa_owner_is_music_artist": false,
            "original_audio_subtype": "mix",
            "original_audio_title": "Mix",
            "original_media_id": 4050796496776169000,
            "overlap_duration_in_ms": null,
            "previous_trend_rank": null,
            "progressive_download_url": "https://scontent-iad3-1.cdninstagram.com/o1/v/t2/f2/m86/AQPRhX14smeC2x2l8yGnk6UwrZECd58AdtQddbU6rozkYK9CcCLLv10UnSSh0OkOSFWunDqCLsXpApD_nVQ9cnTA3e90gxsvkBM.m...",
            "should_allow_audio_editing": false,
            "should_mute_audio": false,
            "time_created": 1797112616,
            "trend_rank": null,
            "volume_data": null,
            "xpost_fb_creator_info": null
          },
          "originality_info": null,
          "professional_clips_upsell_type": 0,
          "reels_on_the_rise_info": null,
          "reusable_text_attribute_string": null,
          "reusable_text_info": null,
          "shopping_info": null,
          "show_achievements": false,
          "show_tips": null,
          "template_info": null,
          "viewer_interaction_settings": null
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
            "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI...",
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
        "created_at": "2026-12-12T21:57:29.000Z",
        "creative_config": null,
        "creator_is_in_premium_reactions_alpha": null,
        "cutout_sticker_info": [],
        "deleted_reason": 0,
        "device_timestamp": 1797112584903187,
        "disable_caption_and_comment": false,
        "display_uri": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-15/958164715_18103635980665630_4253691201201727699_n.jpg?stp=c0.513.1320.1320a_dst-jpg_e35_s1080x1080_sh...",
        "eligible_insights_entrypoints": "NONE",
        "enable_media_notes_production": false,
        "fb_user_tags": {
          "in": []
        },
        "fbid": 18178242607459290,
        "featured_products": [],
        "filter_type": 0,
        "fundraiser_tag": {
          "has_standalone_fundraiser": false
        },
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_liked": false,
        "has_privately_liked": false,
        "has_shared_to_fb": 0,
        "has_tagged_users": true,
        "has_views_fetching": true,
        "hidden_likes_string_variant": -1,
        "hide_stickers_for_original_language": false,
        "hide_view_all_comment_entrypoint": false,
        "id": "4050796496776169083_50101577629",
        "ig_media_sharing_disabled": false,
        "ig_play_count": 3709616,
        "igbio_product": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "estimated_scans_sizes": [
                2882
              ],
              "height": 852,
              "is_spatial_image": false,
              "scans_profile": "e15",
              "url": "https://scontent-iad3-1.cdninstagram.com/v/t51.71878-15/952326802_1577172617577673_1590816143003949462_n.jpg?stp=dst-jpg_e15_p480x480_tt6&_nc_cat=1&ccb=7-5&_...",
              "width": 480
            },
            "igtv_first_frame": {
              "estimated_scans_sizes": [
                2882
              ],
              "height": 852,
              "is_spatial_image": false,
              "scans_profile": "e15",
              "url": "https://scontent-iad3-1.cdninstagram.com/v/t51.71878-15/952326802_1577172617577673_1590816143003949462_n.jpg?stp=dst-jpg_e15_p480x480_tt6&_nc_cat=1&ccb=7-5&_...",
              "width": 480
            },
            "smart_frame": null
          },
          "candidates": [
            {
              "estimated_scans_sizes": [
                6505
              ],
              "height": 853,
              "is_spatial_image": false,
              "scans_profile": "e15",
              "url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-15/958164715_18103635980665630_4253691201201727699_n.jpg?stp=dst-jpg_e15_p480x480_tt6&_nc_cat=1&ig_cache...",
              "width": 480
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 300,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_urls": [
                "https://scontent-iad6-1.cdninstagram.com/v/t51.71878-15/952264368_1658406803154384_592928118477810401_n.jpg?_nc_ht=scontent-iad6-1.cdninstagram.com&_nc_cat=1..."
              ],
              "sprite_width": 1500,
              "thumbnail_duration": 0.4452857142857143,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "video_length": 46.755
            }
          }
        },
        "integrity_review_decision": "pending",
        "invited_coauthor_producers": [],
        "is_affiliate_commission_eligible": false,
        "is_affiliate_post": false,
        "is_comments_gif_composer_enabled": false,
        "is_cutout_sticker_allowed": false,
        "is_dash_eligible": 1,
        "is_educational": null,
        "is_eligible_content_for_post_roll_ad": false,
        "is_eligible_for_autodub": false,
        "is_eligible_for_autodub_upsell": false,
        "is_eligible_for_organic_eager_refresh": false,
        "is_eligible_for_poe": false,
        "is_eligible_for_poe_premium": false,
        "is_eligible_for_rta": false,
        "is_in_profile_grid": false,
        "is_longform_player_eligible": false,
        "is_meta_ai_invocation_blocked_by_author": false,
        "is_open_to_public_submission": false,
        "is_organic_product_tagging_eligible": false,
        "is_paid_partnership": false,
        "is_photo_comments_composer_enabled_for_author": true,
        "is_post_live_clips_media": false,
        "is_quiet_post": false,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_reuse_allowed": false,
        "is_short_drama": false,
        "is_social_ufi_disabled": false,
        "is_third_party_downloads_eligible": true,
        "is_visual_reply_commenter_notice_enabled": true,
        "lat": 28.330070994317,
        "like_and_view_counts_disabled": false,
        "like_count": 163513,
        "lng": -80.661535263062,
        "location": {
          "address": "Low Earth Orbit",
          "city": "",
          "external_source": "facebook_places",
          "facebook_places_id": 1783641135097024,
          "has_viewer_saved": false,
          "lat": 28.330070994317,
          "lng": -80.661535263062,
          "name": "International Space Station",
          "pk": 1783641135097024,
          "short_name": "International Space Station"
        },
        "locations": [],
        "logging_info_token": "GCBkNjEwMDBkNDExZjg0YjgyYThiYmE2OGIyY2ZmNzg4YngDY2NvAA==",
        "media_attributions_data": [],
        "media_cropping_info": {
          "four_by_three_crop": {
            "crop_bottom": 0.900337444445382,
            "crop_left": 0.26625915645313697,
            "crop_right": 0.9997277761164953,
            "crop_top": 0.34976459883689714
          }
        },
        "media_overlay_info": null,
        "media_reposter_bottomsheet_enabled": false,
        "media_type": 2,
        "media_ui_attributions_data": [],
        "media_ui_attributions_data_v2": [],
        "meta_ai_suggested_prompts": [],
        "mezql_token": "",
        "music_metadata": null,
        "mv_link": "https://www.instagram.com/astro_anil?jplx=OG4ybnQ5ajZ0cXJn&utm_source=qr",
        "number_of_qualities": 6,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiN2FiNjg4N2ZlY2Q4NDQyZTg0YmE4MDJjMjc0MGNjNjA0MDUwNzk2NDk2Nzc2MTY5MDgzIn0sInNpZ...",
        "original_height": 1912,
        "original_lang_for_translations": "pt",
        "original_media_has_visual_reply_media": false,
        "original_width": 1076,
        "photo_of_you": false,
        "pk": 4050796496776169000,
        "play_count": 3709616,
        "premium_reaction_count": 0,
        "product_type": "clips",
        "profile_grid_control_enabled": false,
        "related_ads_pivots_media_info": "HANDLED_BY_ASYNC_RAP_ELIGIBILITY",
        "share_count_disabled": false,
        "sharing_friction_info": {
          "bloks_app_url": null,
          "sharing_friction_payload": null,
          "should_have_sharing_friction": false
        },
        "shimmed_mv_link": "https://l.instagram.com/?u=https%3A%2F%2Fwww.instagram.com%2Fastro_anil%3Fjplx%3DOG4ybnQ5ajZ0cXJn%26utm_source%3Dqr&e=AUDgfxbbAyCaQ6BSxRyFcs9mP7N_ijrnsFAHjiT...",
        "shop_routing_user_id": null,
        "should_request_ads": false,
        "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
        "strong_id__": "4050796496776169083_50101577629",
        "subscribe_cta_visible": false,
        "subtype_name_for_REST__": "XDTClipsMedia",
        "taken_at": 1797112649,
        "tappable_elements": [],
        "teen_project_info": null,
        "timeline_pinned_user_ids": [],
        "translated_langs_for_autodub": [],
        "url": "https://www.instagram.com/reel/Dg3UfOnvYZ7/",
        "user": {
          "account_badges": [],
          "account_type": 3,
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
          "fbid_v2": 17841449968892696,
          "feed_post_reshare_disabled": false,
          "full_name": "Anil | Astronaut Space Doctor",
          "has_anonymous_profile_picture": false,
          "id": "50101577629",
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "pk": 50101577629,
          "pk_id": "50101577629",
          "profile_pic_id": "3892672251128843704_50101577629",
          "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/694288695_18070922726665630_4799108392660214100_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3R...",
          "show_account_transparency_details": true,
          "strong_id__": "50101577629",
          "third_party_downloads_enabled": 1,
          "transparency_product_enabled": false,
          "username": "astro_anil"
        },
        "usertags": {
          "in": [
            {
              "position": [
                0
              ],
              "show_category_of_user": false,
              "user": {
                "full_name": "NASA",
                "id": "528817151",
                "is_private": false,
                "is_verified": true,
                "pk": 528817151,
                "pk_id": "528817151",
                "profile_pic_id": "1735715738009579084_528817151",
                "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI...",
                "strong_id__": "528817151",
                "username": "nasa"
              }
            }
          ]
        },
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_dash_manifest": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<MPD xmlns=\"urn:mpeg:dash:schema:mpd:2011\" xmlns:xsi=\"http://www.w3.org/2001/XMLSchema-instance\" xsi:schemaLocation=\"u...",
        "video_duration": 46.755001068115234,
        "video_sticker_locales": [],
        "video_versions": [
          {
            "bandwidth": 800022,
            "fallback": null,
            "height": 1280,
            "id": "1182931781360709v",
            "progressive_identifier": "AA==",
            "type": 101,
            "url": "https://scontent-iad6-1.cdninstagram.com/o1/v/t2/f2/m86/AQOB3bUi50e3vL07xz8-Gfiqh27hJTKWOP6puwHhmXUlLkyl23Bs-H6pWoMQYvJMgcHTAs3LvWbbXDQfzRAOx-HMa2gN5zNds8193...",
            "url_expiration_timestamp_us": null,
            "width": 720
          }
        ],
        "view_state_item_type": 128,
        "viewer_premium_reaction_asset_id": null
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

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-user-reels.json`](../../../catalog/models/scrapecreators/instagram-user-reels.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-user-reels
