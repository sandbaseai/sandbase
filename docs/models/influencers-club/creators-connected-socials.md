# Influencers.club Creators Connected Socials API: pricing, parameters and code examples

`influencers-club/creators-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-connected-socials", "platform": "instagram", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-connected-socials', {'platform': 'instagram', 'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-connected-socials", {
  "platform": "instagram",
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-connected-socials", sandbase.Params{
	"platform": "instagram",
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |

## Details

The Influencers.club Creators Connected Socials API discovers linked social media profiles across multiple platforms for a given creator. It accepts a source platform identifier and user handle, returning matched accounts along with baseline audience and profile metrics. The response includes core statistics such as follower counts, engagement rates, verified status, and external links.

### Use cases

- Map an influencer's multi-platform footprint starting from a single known account.
- Verify whether a creator owns official accounts across YouTube, Twitter, and Instagram.
- Extract shared bio links across connected accounts to locate personal websites or storefronts.
- Aggregate aggregate audience reach across all active social channels for an entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | Platform. |
| `handle` | string | Yes | Handle. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 0.14000000059604645,
      "follower_count": 104226646,
      "full_name": "NASA",
      "gender": "female",
      "has_brand_deals": true,
      "has_link_in_bio": false,
      "is_business": true,
      "is_creator": false,
      "is_verified": true,
      "links_in_bio": [
        "https://go.nasa.gov/astro2026"
      ],
      "location": "United States",
      "platform": "instagram",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/5A9GPvMDyHFM2RLxZas5pEN-lyqCc9-53bcuw8qXA-JMzP3P0R6twMIfvPK3jrUsHj01lcw9eOMZVtUDVNkcZLVEmg1nqm9VLS5zRcCD8cYx...",
      "speaking_language": "en",
      "url": "https://www.instagram.com/nasa",
      "user_id": "528817151",
      "username": "nasa"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result` | List of discovered social media profiles linked to the requested creator. |
| `result[].platform` | The social network of the discovered profile, such as 'instagram', 'youtube', or 'twitter'. |
| `result[].username` | The account handle or identifier used on the specific platform. |
| `result[].user_id` | The platform-specific unique identifier or channel ID for the account. |
| `result[].follower_count` | Total count of followers or subscribers on the target profile. |
| `result[].engagement_percent` | Average engagement rate for the account expressed as a percentage value. |
| `result[].is_verified` | Boolean flag indicating whether the profile has a verified badge on the platform. |
| `result[].links_in_bio` | Array of external URLs found within the account's profile description or bio. |
| `result[].speaking_language` | Two-letter ISO language code representing the primary language detected for the account. |

### Notes

- Requires both `platform` (e.g., 'instagram') and `handle` in the request body.
- Certain profile attributes like `gender` can return null depending on data availability.
- For in-depth audience demographics on an individual account, use [influencers-club/creators-enrich-full](/apis/influencers-club/creators-enrich-full) or platform-specific enrich endpoints like [influencers-club/instagram-creator-enrich](/apis/influencers-club/instagram-creator-enrich).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-connected-socials.json`](../../../catalog/models/influencers-club/creators-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-connected-socials
