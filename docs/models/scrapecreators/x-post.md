# ScrapeCreators X Post API: pricing, parameters and code examples

`scrapecreators/x-post` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Retrieves detailed information about a specific tweet by URL, including the author's profile and engagement metrics.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/x-post", "url": "https://x.com/jack/status/20"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/x-post', {'url': 'https://x.com/jack/status/20'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/x-post", {
  "url": "https://x.com/jack/status/20"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/x-post", sandbase.Params{
	"url": "https://x.com/jack/status/20",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/x-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Tweet URL.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `cache_max_age` | string |  | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the…  |

## Details

This API retrieves metadata, engagement statistics, and author profile details for a specific post on X. It requires the URL of the tweet and accepts optional parameters to trim the response or control cache freshness.

### Use cases

- Collecting like, retweet, reply, and bookmark counts for a specific tweet.
- Extracting the full text content and publication timestamp of a post.
- Retrieving the author's profile metadata, verification status, and follower count.
- Checking whether a post has been edited or remains eligible for editing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/x-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://x.com/jack/status/20"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Tweet URL. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |
| `cache_max_age` | string | No | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the Caching page for details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "__typename": "Tweet",
  "core": {
    "user_results": {
      "result": {
        "__typename": "User",
        "affiliates_highlighted_label": {
          "label": {
            "badge": {
              "url": "https://pbs.twimg.com/profile_images/1285655593592791040/HtwPZgej_bigger.jpg"
            },
            "description": "Square",
            "url": {
              "url": "https://twitter.com/Square",
              "urlType": "DeepLink"
            },
            "userLabelDisplayType": "Badge",
            "userLabelType": "BusinessLabel"
          }
        },
        "avatar": {
          "image_url": "https://pbs.twimg.com/profile_images/1661201415899951105/azNjKOSH_normal.jpg"
        },
        "core": {
          "created_at": "Tue Mar 21 20:50:14 +0000 2006",
          "name": "jack",
          "screen_name": "jack"
        },
        "dm_permissions": {
          "can_dm": false
        },
        "follow_request_sent": false,
        "has_graduated_access": true,
        "id": "VXNlcjoxMg==",
        "is_blue_verified": true,
        "legacy": {
          "default_profile": false,
          "default_profile_image": false,
          "description": "no state is the best state",
          "entities": {
            "description": {}
          },
          "fast_followers_count": 0,
          "favourites_count": 41847,
          "follow_request_sent": false,
          "followers_count": 12425780,
          "friends_count": 3,
          "has_custom_timelines": true,
          "is_translator": false,
          "listed_count": 33128,
          "media_count": 2976,
          "needs_phone_verification": false,
          "normal_followers_count": 12425780,
          "notifications": false,
          "pinned_tweet_ids_str": [
            "1833951636005552366"
          ],
          "possibly_sensitive": false,
          "profile_banner_url": "https://pbs.twimg.com/profile_banners/12/1742427520",
          "profile_interstitial_type": "",
          "statuses_count": 31318,
          "time_zone": "",
          "translator_type": "regular",
          "url": "",
          "utc_offset": 0,
          "withheld_description": "",
          "withheld_scope": ""
        },
        "location": {
          "location": ""
        },
        "media_permissions": {
          "can_media_tag": false
        },
        "parody_commentary_fan_label": "None",
        "privacy": {
          "protected": false
        },
        "profile_bio": {
          "description": "no state is the best state"
        },
        "profile_description_language": "en",
        "profile_image_shape": "Circle",
        "relationship_perspectives": {
          "blocked_by": false,
          "blocking": false,
          "followed_by": false,
          "following": false,
          "muting": false
        },
        "rest_id": "12",
        "super_follow_eligible": false,
        "super_followed_by": false,
        "super_following": false,
        "verification": {
          "verified": false
        }
      }
    }
  },
  "edit_control": {
    "edit_tweet_ids": [
      "20"
    ],
    "editable_until_msecs": "1142976014000",
    "edits_remaining": "5",
    "is_edit_eligible": true
  },
  "grok_analysis_button": true,
  "grok_annotations": {},
  "is_translatable": false,
  "legacy": {
    "bookmark_count": 25496,
    "bookmarked": false,
    "conversation_id_str": "20",
    "created_at": "Tue Mar 21 20:50:14 +0000 2006",
    "display_text_range": [
      0
    ],
    "entities": {},
    "favorite_count": 325104,
    "favorited": false,
    "full_text": "just setting up my twttr",
    "id_str": "20",
    "is_quote_status": false,
    "lang": "en",
    "quote_count": 8114,
    "reply_count": 19255,
    "retweet_count": 125158,
    "retweeted": false,
    "user_id_str": "12"
  },
  "rest_id": "20",
  "success": true,
  "unmention_data": {},
  "views": {
    "state": "Enabled"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `legacy.full_text` | The raw text body of the tweet. |
| `legacy.created_at` | The date and time when the tweet was posted, formatted as a UTC string. |
| `legacy.favorite_count` | The total number of likes the tweet has received. |
| `legacy.retweet_count` | The total number of times the tweet has been retweeted. |
| `legacy.reply_count` | The total number of direct replies to the tweet. |
| `legacy.bookmark_count` | The total number of times users have bookmarked the tweet. |
| `core.user_results.result.core.screen_name` | The handle or screen name of the account that authored the tweet. |
| `core.user_results.result.legacy.followers_count` | The total follower count of the author at the time of scraping. |
| `edit_control.is_edit_eligible` | A boolean indicating whether the tweet can currently be edited. |

### Notes

- The `url` parameter requires a full tweet URL formatted like `https://x.com/jack/status/20`.
- Setting `trim` to true returns a smaller payload, while `cache_max_age` allows returning cached results up to a specified age in days (such as `1d`).
- To fetch multiple posts from an author timeline rather than a single status, use [scrapecreators/x-user-posts](/apis/scrapecreators/x-user-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/x-post.json`](../../../catalog/models/scrapecreators/x-post.json) · Store page: https://www.sandbase.ai/model/scrapecreators/x-post
