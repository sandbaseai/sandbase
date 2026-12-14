# Influencers.club Creators Enrich Profile API: pricing, parameters and code examples

`influencers-club/creators-enrich-profile` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 per call · **Modes:** sync

Enrich by handle profile.

## Pricing

- **$0.1 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-enrich-profile", "handle": "nasa", "platform": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-enrich-profile', {'handle': 'nasa', 'platform': 'discord'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-enrich-profile", {
  "handle": "nasa",
  "platform": "discord"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-enrich-profile", sandbase.Params{
	"handle": "nasa",
	"platform": "discord",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-enrich-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |
| `email_required` | string |  | email required  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Enrich by handle profile. One upstream call, 50 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/enrich-by-handle-profile/public_v1_creators_enrich_handle_profile_create

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-enrich-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa", "platform": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Handle. |
| `platform` | string | Yes | Platform. |
| `email_required` | string | No | email required |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
    "email_status": "valid",
    "email_type": "role_based_email",
    "gender": "male",
    "has_brand_deals": true,
    "instagram": {
      "avg_comments": 1936.5,
      "avg_likes": 215938,
      "biography": "I promise I won't overdo the filters.",
      "engagement_percent": 2.04,
      "follower_count": 5302316,
      "following_count": 583,
      "full_name": "Marques Brownlee",
      "is_verified": true,
      "most_recent_post_date": "2026-10-27",
      "niche_class": [
        "Lifestyle"
      ],
      "username": "mkbhd"
    },
    "instagram_link": "https://www.instagram.com/mkbhd",
    "is_creator": true,
    "links_in_bio": [
      "https://mkbhd.com/"
    ],
    "location": "New York City, New York, United States",
    "speaking_language": "en"
  }
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-profile.json`](../../../catalog/models/influencers-club/creators-enrich-profile.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-profile
