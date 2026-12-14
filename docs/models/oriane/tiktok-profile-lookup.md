# Oriane Tiktok Profile Lookup API: pricing, parameters and code examples

`oriane/tiktok-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.084 per call · **Modes:** sync

Pass a canonical TikTok profile URL to look up account details in Oriane's index.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/tiktok-profile-lookup", "url": "https://www.tiktok.com/@nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/tiktok-profile-lookup', {'url': 'https://www.tiktok.com/@nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/tiktok-profile-lookup", {
  "url": "https://www.tiktok.com/@nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/tiktok-profile-lookup", sandbase.Params{
	"url": "https://www.tiktok.com/@nasa",
})
```

Same call via the path form: `POST /v1/api/oriane/tiktok-profile-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok profile URL.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

This API retrieves indexed TikTok profile data using a canonical TikTok profile URL. Depending on the requested projection level, it returns core identity attributes, biography details, engagement statistics, and platform metadata. You must supply a canonical profile URL, with an optional projection level to control field detail.

### Use cases

- Verify TikTok creator identity and check for platform verification badges.
- Track engagement metrics such as total follower count, like count, and published post volume.
- Extract public contact links and bio descriptions for creator outreach workflows.
- Map canonical TikTok profile URLs to permanent internal platform identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/tiktok-profile-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok profile URL. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageFollowersCount": 2638730,
      "averageFollowingCount": 23,
      "averageLikesCount": 13190187,
      "averagePostsCount": 73,
      "totalFollowersCount": 2638730,
      "totalFollowingCount": 23,
      "totalLikesCount": 13190187,
      "totalPostsCount": 73
    },
    "results": [
      {
        "bio": "Making the seemingly impossible, possible.✨",
        "bioLink": "https://go.nasa.gov/RomanPixels",
        "displayName": "NASA",
        "followersCount": 2638730,
        "followingCount": 23,
        "handle": "nasa",
        "id": "prf_12f66ba2325eed3c9b60dcda4a5a",
        "isPrivate": false,
        "isVerified": true,
        "likesCount": 13190187,
        "locationCompleteAddress": null,
        "locationLatitude": null,
        "locationLongitude": null,
        "locationPlatformId": null,
        "platform": "tiktok",
        "platformId": "7664638705177150477",
        "postsCount": 73,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/tiktok/nasa/pfp.webp",
        "profileUrl": "https://www.tiktok.com/@nasa"
      }
    ]
  },
  "metadata": {
    "executionTime": 103,
    "pagination": {
      "limit": 1,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797196980443
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.averageFollowersCount` | The average follower count computed across the returned profiles in the response. |
| `data.aggregations.totalLikesCount` | The cumulative count of likes across all matching profile results. |
| `data.results[].bio` | The plain text biographical description displayed on the user's TikTok profile. |
| `data.results[].bioLink` | The external website URL included in the TikTok account's bio. |
| `data.results[].followersCount` | The total number of TikTok accounts following this profile. |
| `data.results[].isVerified` | A boolean indicating whether the account holds verified status on TikTok. |
| `data.results[].platformId` | The native numerical account identifier assigned by TikTok as a string. |
| `data.results[].postsCount` | The total number of video posts published by the account. |
| `metadata.executionTime` | The time taken to process the query, measured in milliseconds. |
| `metadata.pagination.totalCount` | The total number of matching profiles found in the index for the query. |

### Notes

- Only canonical profile URLs (e.g., https://www.tiktok.com/@nasa) are supported; short links and video post URLs will not return results.
- The endpoint returns at most one profile match per request; empty search results do not trigger automatic ingestion.
- Detail levels can be adjusted using the 'projection' parameter ('basic', 'default', or 'full'), where higher projections include fields like language and public emails.
- To discover accounts across query filters instead of direct profile URLs, use [oriane/tiktok-profiles-search](/apis/oriane/tiktok-profiles-search).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/tiktok-profile-lookup.json`](../../../catalog/models/oriane/tiktok-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/tiktok-profile-lookup
