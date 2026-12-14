# Influencers.club Tiktok Creator Enrich API: pricing, parameters and code examples

`influencers-club/tiktok-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Enrich by handle profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/tiktok-creator-enrich", "url": "https://www.tiktok.com/@mrbeast"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/tiktok-creator-enrich', {'url': 'https://www.tiktok.com/@mrbeast'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/tiktok-creator-enrich", {
  "url": "https://www.tiktok.com/@mrbeast"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/tiktok-creator-enrich", sandbase.Params{
	"url": "https://www.tiktok.com/@mrbeast",
})
```

Same call via the path form: `POST /v1/api/influencers-club/tiktok-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

The Influencers.club TikTok Creator Enrich API retrieves detailed profile metadata, contact details, and platform statistics for a specified TikTok account. It requires a canonical TikTok profile URL and supports an optional filter parameter to require contact email addresses. The response delivers creator demographics, presence on other social platforms, and core TikTok engagement metrics.

### Use cases

- Verify business contact emails and phone numbers for influencer outreach campaigns.
- Evaluate creator engagement rates and average like counts before booking sponsored TikTok content.
- Detect whether a TikTok creator maintains active accounts on other platforms like YouTube, Instagram, or Twitch.
- Filter candidate creators by classified niche categories and estimated audience age groups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/tiktok-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@mrbeast"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "age_group": {
      "max": 31,
      "min": 23
    },
    "contact_phone_number": "+19172596364",
    "creator_has": {
      "instagram": true,
      "tiktok": true,
      "twitch": true,
      "twitter": true,
      "youtube": true
    },
    "email": "contact@mrbeastbusiness.com",
    "email_status": "valid",
    "email_type": "role_based_email",
    "first_name": "Chucky",
    "gender": "male",
    "has_brand_deals": true,
    "has_link_in_bio": true,
    "instagram_link": null,
    "is_business": false,
    "is_creator": true,
    "links_in_bio": [
      "https://youtu.be/q6fgVVmdpgY?is=jR5lBXHINK-_dlRh"
    ],
    "location": "New York, United States",
    "other_links": [
      "https://friendsofthechildren.org/"
    ],
    "speaking_language": "en",
    "tiktok": {
      "avg_likes": 4076569.09,
      "biography": "Check out my new video!👇",
      "duet_setting": false,
      "engagement_percent": 11.33376542224652,
      "exists": true,
      "follower_count": 150032414,
      "following_count": 346,
      "full_name": "MrBeast",
      "is_ad": true,
      "is_commerce": false,
      "is_private": false,
      "is_verified": true,
      "language_code": [
        "en"
      ],
      "links_in_bio": [
        "https://www.youtu.be/3KTT5gaJoag"
      ],
      "mention_status": null,
      "most_recent_post_date": "2026-12-13",
      "niche_class": [
        "Lifestyle"
      ],
      "paid_partnership": true,
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/Q3ubzZCeFAD1EOHNW7T2TY-b9O4NGpP8dow9iTzlT78WOlswEyz8mXAGly-mqECuW8uXBNhRc2LPfoK6gxt5I7KSJ3m6ftQuQbtUYykShF1P...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/_CzhMjI6JaAZyj87oZdrhtV3-fUE3u436CN0CzoKNHCg47-n-u_7EwOd43H5XxBfFsTPJ8N3wlqY42R1CbS0suVxKIVb-_WGXKj14sHPklAC...",
      "region": "Canada",
      "sec_user_id": "MS4wLjABAAAABKjQkOz_IIzXXzEAl_9LGsWhvK-gBnlczwRPXK8EmxAp6K3X0qiaP5_OEqmm0XwG",
      "streamer": false,
      "tt_seller": null,
      "user_id": "6614519312189947909",
      "username": "mrbeast",
      "uses_link_in_bio": false,
      "video_count": 512
    },
    "tiktok_link": "https://www.tiktok.com/@6614519312189947909",
    "twitch_link": null,
    "twitter_link": null,
    "youtube_link": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | The contact email address associated with the creator profile. |
| `result.email_status` | Verification status of the creator's email address, such as 'valid'. |
| `result.creator_has` | Object containing boolean flags indicating whether the creator has accounts on external platforms like YouTube, Twitter, and Instagram. |
| `result.location` | The general geographic location of the creator expressed as city and country. |
| `result.tiktok.follower_count` | Total number of TikTok followers the creator has. |
| `result.tiktok.engagement_percent` | The creator's TikTok engagement rate represented as a percentage. |
| `result.tiktok.avg_likes` | Average number of likes received per TikTok video. |
| `result.tiktok.niche_class[]` | Content category tags assigned to the creator's TikTok account. |
| `result.tiktok.sec_user_id` | TikTok's internal secure user identifier string for the account. |

### Notes

- The 'url' parameter must be a full canonical TikTok profile URL (e.g., 'https://www.tiktok.com/@mrbeast'); shortened links are not supported.
- Optional attributes like external profile links, specific bio links, or mention status may return null or be excluded when data is unavailable.
- To extract raw post metrics or specific TikTok video data, use [influencers-club/tiktok-creator-posts](/apis/influencers-club/tiktok-creator-posts) or [influencers-club/tiktok-video-details](/apis/influencers-club/tiktok-video-details).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/tiktok-creator-enrich.json`](../../../catalog/models/influencers-club/tiktok-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/tiktok-creator-enrich
