# Influencers.club Creators Audience Overlap API: pricing, parameters and code examples

`influencers-club/creators-audience-overlap` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.5 per call · **Modes:** sync

Audience Overlap.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.5)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-audience-overlap", "platform": "instagram", "creators": ["mkbhd", "unboxtherapy"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-audience-overlap', {'platform': 'instagram', 'creators': ['mkbhd', 'unboxtherapy']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-audience-overlap", {
  "platform": "instagram",
  "creators": [
    "mkbhd",
    "unboxtherapy"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-audience-overlap", sandbase.Params{
	"platform": "instagram",
	"creators": []any{"mkbhd", "unboxtherapy"},
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-audience-overlap` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `creators` | array | yes | Creators.  |
| `platform` | string | yes | Platform.  |

## Details

This API calculates audience overlap metrics across two or more creators on a specified social media platform. It requires a target platform name and an array of creator usernames in the request body. The response returns aggregate follower counts, deduplicated unique audience totals, and per-creator overlap ratios.

### Use cases

- Estimate deduplicated reach before signing multiple influencers for the same brand campaign.
- Identify creators who share minimal audience overlap to maximize campaign footprint.
- Assess audience saturation when sponsoring partner creators within the same niche.
- Compare shared follower percentages between competing influencer profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-audience-overlap" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "creators": ["mkbhd", "unboxtherapy"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | Platform. |
| `creators` | array<string> | Yes | Creators. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "basics": {
    "total_followers": 8102210,
    "total_unique_followers": 6923935
  },
  "details": [
    {
      "followers": 2798760,
      "overlapping_percentage": 0.420999,
      "unique_percentage": 0.579001,
      "user": {
        "engagements": 2010,
        "followers": 2798760,
        "fullname": "Lewis Hilsenteger",
        "is_verified": true,
        "stats": [
          {
            "engagements": 2010,
            "post_type": "all"
          }
        ],
        "url": "https://www.instagram.com/unboxtherapy",
        "user_id": "30588147",
        "username": "unboxtherapy"
      },
      "user_id": "30588147",
      "username": "unboxtherapy"
    }
  ],
  "status": true,
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `basics.total_followers` | Combined sum of all queried creators' follower counts without deduplication. |
| `basics.total_unique_followers` | Total deduplicated count of unique followers across all evaluated creators. |
| `details[].username` | Handle or username of the evaluated creator. |
| `details[].followers` | Total follower count for the individual creator. |
| `details[].overlapping_percentage` | Fraction of the creator's audience that also follows at least one other creator in the request, formatted as a decimal between 0 and 1. |
| `details[].unique_percentage` | Fraction of the creator's audience that does not follow any other creator in the request, formatted as a decimal between 0 and 1. |
| `details[].user.fullname` | Display name listed on the creator's profile. |
| `details[].user.stats[].post_type` | Media type for the engagement metric breakdown, such as all or reels. |

### Notes

- Provide creator handles as a list of strings along with the matching platform name, such as instagram.
- Overlap and unique proportions are expressed as float values where 1.0 represents 100%.
- To retrieve individual audience demographics and performance data for a single creator, query [influencers-club/creators-enrich-analytics](/apis/influencers-club/creators-enrich-analytics) or [influencers-club/creators-enrich-full](/apis/influencers-club/creators-enrich-full).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.5 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-audience-overlap.json`](../../../catalog/models/influencers-club/creators-audience-overlap.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-audience-overlap
