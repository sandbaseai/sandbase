# Oriane Instagram Profile Lookup API: pricing, parameters and code examples

`oriane/instagram-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.084 per call · **Modes:** sync

Pass a canonical Instagram profile URL to look up account details in Oriane's index.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/instagram-profile-lookup", "url": "https://www.instagram.com/nasa/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/instagram-profile-lookup', {'url': 'https://www.instagram.com/nasa/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/instagram-profile-lookup", {
  "url": "https://www.instagram.com/nasa/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/instagram-profile-lookup", sandbase.Params{
	"url": "https://www.instagram.com/nasa/",
})
```

Same call via the path form: `POST /v1/api/oriane/instagram-profile-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram profile URL.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

This API retrieves metadata for indexed Instagram accounts using a canonical profile URL. Returned data includes account identifiers, display names, follower and following counts, post totals, and biography details based on the selected projection. It accepts a profile URL and an optional projection parameter.

### Use cases

- Verifying an influencer's follower count and verification status during creator onboarding.
- Enriching CRM contact entries with public bio text, website links, and platform IDs.
- Validating account authenticity and public visibility before running outreach campaigns.
- Extracting current profile photo links and post counts for social media dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/instagram-profile-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/nasa/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram profile URL. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageFollowersCount": 104313579,
      "averageFollowingCount": 92,
      "averageLikesCount": null,
      "averagePostsCount": 4927,
      "totalFollowersCount": 104313579,
      "totalFollowingCount": 92,
      "totalLikesCount": null,
      "totalPostsCount": 4927
    },
    "results": [
      {
        "bio": "Making the seemingly impossible, possible. ✨",
        "bioLink": "https://www.nasa.gov",
        "displayName": "NASA",
        "followersCount": 104313579,
        "followingCount": 92,
        "handle": "nasa",
        "id": "prf_da1e2ecfcff9e7db83435e4c470b",
        "isPrivate": false,
        "isVerified": true,
        "likesCount": null,
        "locationCompleteAddress": null,
        "locationLatitude": 0,
        "locationLongitude": 0,
        "locationPlatformId": "54971236771",
        "platform": "instagram",
        "platformId": "528817151",
        "postsCount": 4927,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/instagram/nasa/pfp.webp",
        "profileUrl": "https://www.instagram.com/nasa/"
      }
    ]
  },
  "metadata": {
    "executionTime": 232,
    "pagination": {
      "limit": 1,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797196978720
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.results[].handle` | The account username without the leading at-symbol. |
| `data.results[].displayName` | The display name set on the Instagram account. |
| `data.results[].followersCount` | The total number of accounts following this profile. |
| `data.results[].followingCount` | The total number of accounts this profile follows. |
| `data.results[].postsCount` | The total count of posts published by the account. |
| `data.results[].isVerified` | Boolean indicating whether the account holds verified badge status. |
| `data.results[].bio` | The biography text displayed on the account profile. |
| `data.results[].profileUrl` | The canonical web URL of the Instagram profile. |
| `metadata.executionTime` | The server-side query processing duration in milliseconds. |

### Notes

- The url parameter requires a canonical Instagram profile URL; short links and post URLs are not supported.
- Lookups match against indexed accounts and return at most one result in the results array.
- Accounts not found in the index return an empty results list.
- To search for accounts by criteria rather than an exact URL, use [oriane/instagram-profiles-search](/apis/oriane/instagram-profiles-search).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/instagram-profile-lookup.json`](../../../catalog/models/oriane/instagram-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/instagram-profile-lookup
