# Influencers.club X Connected Socials API: pricing, parameters and code examples

`influencers-club/x-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/x-connected-socials", "url": "https://www.twitter.com/nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/x-connected-socials', {'url': 'https://www.twitter.com/nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/x-connected-socials", {
  "url": "https://www.twitter.com/nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/x-connected-socials", sandbase.Params{
	"url": "https://www.twitter.com/nasa",
})
```

Same call via the path form: `POST /v1/api/influencers-club/x-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical X profile URL, such as https://x.com/mkbhd. Short links are unsupported.  |

## Details

This API retrieves known social media profiles linked to a given X (formerly Twitter) account. It accepts a canonical X profile URL and returns an array of associated cross-platform profiles including Instagram, YouTube, and X itself. Each matched profile includes audience metrics, verification status, and profile metadata.

### Use cases

- Discovering a creator's presence on platforms like YouTube and Instagram using their X account handle.
- Aggregating total follower reach across multiple platforms for an X creator.
- Verifying cross-network identity and official URLs for brand safety and influencer onboarding.
- Extracting bio external links and engagement metrics associated with connected social accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/x-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.twitter.com/nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical X profile URL, such as https://x.com/mkbhd. Short links are unsupported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 0.14000000059604645,
      "follower_count": 104226646,
      "full_name": "NASA",
      "gender": null,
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
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/duuZZzsCM6v95GplbMk8JxaO6dKK0xEASX3-gtyMvxub_NCCMqVW2TVRu1exm46zd7yavqRJrUUwj6i6_HgHv8V50DzpvXnmFhQTkZZz9KJ9...",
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
| `result[]` | List of social media accounts associated with the provided X profile. |
| `result[].platform` | The social media platform name, such as 'instagram', 'youtube', or 'twitter'. |
| `result[].username` | The account username or handle on the target platform. |
| `result[].follower_count` | Total number of followers on the specific platform. |
| `result[].engagement_percent` | Average engagement rate on the target platform expressed as a percentage. |
| `result[].is_verified` | Boolean indicating whether the profile has a verified badge on that platform. |
| `result[].links_in_bio` | Array of destination URLs found in the account's public bio. |
| `result[].profile_picture` | Direct URL pointing to the cached profile avatar image. |
| `result[].user_id` | The platform-specific unique user identifier. |

### Notes

- The request requires a canonical X or Twitter profile URL (e.g., 'https://x.com/nasa'); shortened URLs are not supported.
- Fields such as 'gender' may return empty strings or null depending on platform availability.
- To retrieve full engagement breakdowns and demographic analytics for the primary account, consider using [influencers-club/x-creator-enrich](/apis/influencers-club/x-creator-enrich).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/x-connected-socials.json`](../../../catalog/models/influencers-club/x-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/x-connected-socials
