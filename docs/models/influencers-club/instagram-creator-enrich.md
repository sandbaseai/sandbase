# Influencers.club Instagram Creator Enrich API: pricing, parameters and code examples

`influencers-club/instagram-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/instagram-creator-enrich", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/instagram-creator-enrich', {'url': 'https://www.instagram.com/mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/instagram-creator-enrich", {
  "url": "https://www.instagram.com/mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/instagram-creator-enrich", sandbase.Params{
	"url": "https://www.instagram.com/mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/instagram-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

This API retrieves enriched profile details, verified contact information, and performance metrics for a creator using their canonical Instagram profile URL. It returns estimated demographics, platform engagement rates, and linked external websites. An optional parameter allows callers to require an email in the response.

### Use cases

- Retrieve verified creator business emails for influencer marketing campaigns.
- Evaluate account engagement rates, follower counts, and average likes before booking sponsorships.
- Verify whether a creator has existing brand deals and linked storefronts in their bio.
- Screen creator profiles by inferred age range, gender, and geographic location.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/instagram-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "age_group": {
      "max": 33,
      "min": 25
    },
    "creator_has": {
      "instagram": true,
      "tiktok": true,
      "twitter": true,
      "youtube": true
    },
    "email": "business@mkbhd.com",
    "email_status": "valid",
    "email_type": "role_based_email",
    "first_name": "@mkbhd",
    "gender": "male",
    "has_brand_deals": true,
    "has_link_in_bio": false,
    "instagram": {
      "account_type": 2,
      "avg_comments": 967.25,
      "avg_likes": 90708.58,
      "biography": "I promise I won't overdo the filters.",
      "engagement_percent": 1.223,
      "exists": true,
      "follower_count": 5305010,
      "following_count": 591,
      "full_name": "Marques Brownlee",
      "has_profile_pic": true,
      "is_business_account": true,
      "is_private": false,
      "is_verified": true,
      "language_code": [
        "en"
      ],
      "links_in_bio": [
        "https://www.mkbhd.com/"
      ],
      "most_recent_post_date": "2026-12-09",
      "niche_class": [
        "Lifestyle"
      ],
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/ryqNfNUin99GxCKBfkGyLpzQT6shEy5bR1mrdNCbyq_ukX6cAsLBhAe_bI42OuPemie87GD_YZfrp-A4sm826KlyIymJr3JkaKKtbw0K2qP9...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/KK8Jc3NKrigf8prjtj-CVrfRpg1szeIpGdklLfA8o1DkEUhtK0hxeJ8HorgmCToWZCMr-arZJy-OWqu_FIhwZpDLFfCL7wT8UGaUQHM6L7aC...",
      "streamer": false,
      "userid": "28943446",
      "username": "mkbhd",
      "uses_link_in_bio": false,
      "video_content_creator": true
    },
    "instagram_link": "https://www.instagram.com/mkbhd",
    "is_business": false,
    "is_creator": true,
    "links_in_bio": [
      "http://youtube.com/MKBHD"
    ],
    "location": "New York City, New York, United States",
    "other_links": [
      "https://twitter.com/MKBHD/status/2012284040762490899/video/1"
    ],
    "speaking_language": "en",
    "tiktok_link": null,
    "twitter_link": null,
    "youtube_link": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | Direct contact or business email address associated with the profile. |
| `result.email_status` | Verification status of the discovered email address, such as valid. |
| `result.age_group.min` | Lower bound of the creator's estimated age group in years. |
| `result.instagram.follower_count` | Total number of accounts following the Instagram profile. |
| `result.instagram.avg_likes` | Average number of likes received per recent post. |
| `result.instagram.engagement_percent` | Audience engagement rate expressed as a percentage. |
| `result.instagram.is_verified` | Boolean flag indicating if the creator's Instagram account holds verified status. |
| `result.location` | Inferred or declared geographic location string of the creator. |
| `result.links_in_bio[]` | List of outbound URLs extracted from the creator's Instagram biography. |

### Notes

- The url parameter requires a full canonical Instagram profile URL; short links are not supported.
- Associated platform links (such as tiktok_link or youtube_link) return null when an external profile is not linked or detected.
- To retrieve individual media items and content metrics for an account, see [influencers-club/instagram-creator-posts](/apis/influencers-club/instagram-creator-posts).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/instagram-creator-enrich.json`](../../../catalog/models/influencers-club/instagram-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/instagram-creator-enrich
