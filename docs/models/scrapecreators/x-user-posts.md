# ScrapeCreators X User Posts API: pricing, parameters and code examples

`scrapecreators/x-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches tweets from a Twitter user's profile by handle.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/x-user-posts", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/x-user-posts', {'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/x-user-posts", {
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/x-user-posts", sandbase.Params{
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/x-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `handle` | string | yes | Twitter handle.  |

## Details

A list under tweets, one row per item. The response also carries success. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches tweets from a Twitter user's profile by handle. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/x-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Twitter handle. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "success": true,
  "tweets": [
    {
      "__typename": "Tweet",
      "core": {
        "user_results": {
          "result": {
            "__typename": "User",
            "affiliates_highlighted_label": {},
            "has_graduated_access": true,
            "id": "VXNlcjoxMTM0ODI4Mg==",
            "is_blue_verified": true,
            "legacy": {
              "blocked_by": false,
              "blocking": false,
              "can_dm": false,
              "can_media_tag": false,
              "created_at": "Wed Dec 19 20:20:32 +0000 2007",
              "default_profile": false,
              "default_profile_image": false,
              "description": "Making the seemingly impossible, possible. ✨",
              "entities": {
                "description": {},
                "url": {
                  "urls": [
                    {
                      "display_url": "nasa.gov",
                      "expanded_url": "http://www.nasa.gov/",
                      "indices": [
                        0
                      ],
                      "url": "https://t.co/9NkQJKAnuU"
                    }
                  ]
                }
              },
              "fast_followers_count": 0,
              "favourites_count": 17146,
              "follow_request_sent": false,
              "followed_by": false,
              "followers_count": 92016432,
              "following": false,
              "friends_count": 115,
              "has_custom_timelines": true,
              "is_translator": false,
              "listed_count": 96936,
              "location": "Pale Blue Dot",
              "media_count": 28288,
              "muting": false,
              "name": "NASA",
              "needs_phone_verification": false,
              "normal_followers_count": 92016432,
              "notifications": false,
              "pinned_tweet_ids_str": [
                "2130037478379663637"
              ],
              "possibly_sensitive": false,
              "profile_banner_url": "https://pbs.twimg.com/profile_banners/11348282/1796679836",
              "profile_image_url_https": "https://pbs.twimg.com/profile_images/1321163587679784960/0ZxKlEKB_normal.jpg",
              "profile_interstitial_type": "",
              "protected": false,
              "screen_name": "NASA",
              "statuses_count": 74650,
              "time_zone": "",
              "translator_type": "regular",
              "url": "https://t.co/9NkQJKAnuU",
              "utc_offset": 0,
              "verified": false,
              "verified_type": "Government",
              "withheld_description": "",
              "withheld_scope": ""
            },
            "profile_image_shape": "Square",
            "rest_id": "11348282",
            "super_follow_eligible": false,
            "super_followed_by": false,
            "super_following": false,
            "tipjar_settings": {
              "bandcamp_handle": "",
              "bitcoin_handle": "",
              "cash_app_handle": "",
              "ethereum_handle": "",
              "gofundme_handle": "",
              "is_enabled": false,
              "patreon_handle": "",
              "pay_pal_handle": "",
              "venmo_handle": ""
            }
          }
        }
      },
      "edit_control": {
        "edit_tweet_ids": [
          "2130037478379663637"
        ],
        "editable_until_msecs": "1796679083000",
        "edits_remaining": "5",
        "is_edit_eligible": true
      },
      "is_translatable": false,
      "legacy": {
        "bookmark_count": 18964,
        "bookmarked": false,
        "conversation_id_str": "2130037478379663637",
        "created_at": "Mon Dec 07 20:31:23 +0000 2026",
        "display_text_range": [
          0
        ],
        "entities": {
          "media": [
            {
              "allow_download_status": {
                "allow_download": true
              },
              "display_url": "pic.x.com/eQh0qneSlW",
              "expanded_url": "https://x.com/NASA/status/2130037478379663637/photo/1",
              "ext_alt_text": "A Roman image of the Carina Nebula Complex reveals a celestial scene covered in patches of primary colors. It’s blanketed by millions of stars, giving the ba...",
              "ext_media_availability": {
                "status": "Available"
              },
              "features": {
                "all": {
                  "tags": [
                    {
                      "name": "NASA JPL",
                      "screen_name": "NASAJPL",
                      "type": "user",
                      "user_id": "19802879"
                    }
                  ]
                },
                "large": {
                  "faces": []
                },
                "medium": {
                  "faces": []
                },
                "orig": {
                  "faces": []
                },
                "small": {
                  "faces": []
                }
              },
              "id_str": "2130035762536050688",
              "indices": [
                177
              ],
              "media_key": "3_2130035762536050688",
              "media_results": {
                "result": {
                  "media_key": "3_2130035762536050688"
                }
              },
              "media_url_https": "https://pbs.twimg.com/media/HY9oPZjW8AA6ZJJ.jpg",
              "original_info": {
                "focus_rects": [
                  {
                    "h": 605,
                    "w": 1080,
                    "x": 0,
                    "y": 745
                  }
                ],
                "height": 1350,
                "width": 1080
              },
              "sizes": {
                "large": {
                  "h": 1350,
                  "resize": "fit",
                  "w": 1080
                },
                "medium": {
                  "h": 1200,
                  "resize": "fit",
                  "w": 960
                },
                "small": {
                  "h": 680,
                  "resize": "fit",
                  "w": 544
                },
                "thumb": {
                  "h": 150,
                  "resize": "crop",
                  "w": 150
                }
              },
              "type": "photo",
              "url": "https://t.co/eQh0qneSlW"
            }
          ],
          "urls": [
            {
              "display_url": "nasa.gov/RomanFirstImag…",
              "expanded_url": "https://www.nasa.gov/RomanFirstImages/",
              "indices": [
                153
              ],
              "url": "https://t.co/i3R23NIXEv"
            }
          ],
          "user_mentions": [
            {
              "id_str": "1854812412",
              "indices": [
                103
              ],
              "name": "Nancy Grace Roman Space Telescope",
              "screen_name": "NASARoman"
            }
          ]
        },
        "extended_entities": {
          "media": [
            {
              "allow_download_status": {
                "allow_download": true
              },
              "display_url": "pic.x.com/eQh0qneSlW",
              "expanded_url": "https://x.com/NASA/status/2130037478379663637/photo/1",
              "ext_alt_text": "A Roman image of the Carina Nebula Complex reveals a celestial scene covered in patches of primary colors. It’s blanketed by millions of stars, giving the ba...",
              "ext_media_availability": {
                "status": "Available"
              },
              "features": {
                "all": {
                  "tags": [
                    {
                      "name": "NASA JPL",
                      "screen_name": "NASAJPL",
                      "type": "user",
                      "user_id": "19802879"
                    }
                  ]
                },
                "large": {
                  "faces": []
                },
                "medium": {
                  "faces": []
                },
                "orig": {
                  "faces": []
                },
                "small": {
                  "faces": []
                }
              },
              "id_str": "2130035762536050688",
              "indices": [
                177
              ],
              "media_key": "3_2130035762536050688",
              "media_results": {
                "result": {
                  "media_key": "3_2130035762536050688"
                }
              },
              "media_url_https": "https://pbs.twimg.com/media/HY9oPZjW8AA6ZJJ.jpg",
              "original_info": {
                "focus_rects": [
                  {
                    "h": 605,
                    "w": 1080,
                    "x": 0,
                    "y": 745
                  }
                ],
                "height": 1350,
                "width": 1080
              },
              "sizes": {
                "large": {
                  "h": 1350,
                  "resize": "fit",
                  "w": 1080
                },
                "medium": {
                  "h": 1200,
                  "resize": "fit",
                  "w": 960
                },
                "small": {
                  "h": 680,
                  "resize": "fit",
                  "w": 544
                },
                "thumb": {
                  "h": 150,
                  "resize": "crop",
                  "w": 150
                }
              },
              "type": "photo",
              "url": "https://t.co/eQh0qneSlW"
            }
          ]
        },
        "favorite_count": 100666,
        "favorited": false,
        "full_text": "Seven images. Hundreds of thousands of light-years in view. Take it all in.\n\nThis is our first look at @NASARoman's view of the cosmos. Dive in further: http...",
        "id_str": "2130037478379663637",
        "is_quote_status": false,
        "lang": "en",
        "possibly_sensitive": false,
        "possibly_sensitive_editable": true,
        "quote_count": 3595,
        "reply_count": 2057,
        "retweet_count": 21650,
        "retweeted": false,
        "user_id_str": "11348282"
      },
      "quick_promote_eligibility": {
        "eligibility": "IneligibleUserUnauthorized"
      },
      "rest_id": "2130037478379663637",
      "unmention_data": {},
      "url": "https://x.com/NASA/status/2130037478379663637",
      "views": {
        "count": "9248866",
        "state": "EnabledWithCount"
      }
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/x-user-posts.json`](../../../catalog/models/scrapecreators/x-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/x-user-posts
