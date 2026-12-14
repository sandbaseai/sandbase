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

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Enrich by handle profile. One upstream call, 50 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/enrich-by-handle-profile/public_v1_creators_enrich_handle_profile_create Platform is fixed to Instagram; pass the canonical Instagram profile URL as url.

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

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/instagram-creator-enrich.json`](../../../catalog/models/influencers-club/instagram-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/instagram-creator-enrich
