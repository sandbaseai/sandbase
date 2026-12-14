# Oriane Instagram Profiles Search API: pricing, parameters and code examples

`oriane/instagram-profiles-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.42 per call · **Modes:** sync

Search Oriane's indexed Instagram profiles, bios and follower counts.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `output.data?.alexandria != nil ? 0.0 : (0.042 * Math.max(1.0, Math.min(200.0, (output.data?.data?.results != nil ? len(output.data.data.results) : (params.limit ?? 10)) * 1.0)))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/instagram-profiles-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/instagram-profiles-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/instagram-profiles-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/instagram-profiles-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/oriane/instagram-profiles-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bio` | string |  | Text to match in the bio. Provide this or another search field; multiple fields must all match.  |
| `sort` | string |  | Comma-separated sort fields with optional :asc or :desc. Profiles: followersCount, createdAt, updatedAt. Posts: viewsCount, likesCount, sharesCount, commentsCount, interactionsCount, engagementRatePerViews,…  |
| `limit` | number |  | Maximum rows, 1 to 100, default 10. Each returned row is charged; the call reserves limit times the row price before it runs.  |
| `handle` | string |  | Account username to match exactly, for example mrbeast. A leading @ is optional; usernames are matched without regard to case. Provide this or another search field; multiple fields must all match.  |
| `offset` | number |  | Result offset, default 0. Exact handle searches return at most one profile and require offset 0; paginate displayName or bio searches instead.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |
| `displayName` | string |  | Text to match in the display name. Provide this or another search field; multiple fields must all match.  |

## Details

The Oriane Instagram Profiles Search API queries an index of Instagram accounts and returns profile details, bios, and follower statistics. Requests require at least one search filter: handle, displayName, or bio. Responses provide individual profile records along with aggregated account metrics across the result set.

### Use cases

- Locate Instagram accounts that mention specific industry keywords or topics within their bio text.
- Resolve an exact Instagram username to its account ID, verification status, and direct profile URL.
- Search creators by display name and rank the matching results by follower count.
- Compute aggregate follower and post averages across a subset of indexed Instagram profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/instagram-profiles-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | No | Account username to match exactly, for example mrbeast. A leading @ is optional; usernames are matched without regard to case. Provide this or another search field; multiple fields must all match. |
| `displayName` | string | No | Text to match in the display name. Provide this or another search field; multiple fields must all match. |
| `bio` | string | No | Text to match in the bio. Provide this or another search field; multiple fields must all match. |
| `limit` | number | No | Maximum rows, 1 to 100, default 10. Each returned row is charged; the call reserves limit times the row price before it runs. |
| `offset` | number | No | Result offset, default 0. Exact handle searches return at most one profile and require offset 0; paginate displayName or bio searches instead. |
| `sort` | string | No | Comma-separated sort fields with optional :asc or :desc. Profiles: followersCount, createdAt, updatedAt. Posts: viewsCount, likesCount, sharesCount, commentsCount, interactionsCount, engagementRatePerViews, engagementRatePerFollowers, profileFollowersCount, publishedAt, visualSimilarity, transcriptRelevance. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageFollowersCount": 104321978,
      "averageFollowingCount": 92,
      "averageLikesCount": null,
      "averagePostsCount": 4927,
      "totalFollowersCount": 104321978,
      "totalFollowingCount": 92,
      "totalLikesCount": null,
      "totalPostsCount": 4927
    },
    "results": [
      {
        "bio": "Making the seemingly impossible, possible. ✨",
        "bioLink": "https://www.nasa.gov",
        "displayName": "NASA",
        "followersCount": 104321978,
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
    "executionTime": 101,
    "pagination": {
      "limit": 10,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797263164336
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.averageFollowersCount` | The mean follower count calculated across the matching profiles in the search results. |
| `data.results[].handle` | The Instagram account username, excluding any leading '@' symbol. |
| `data.results[].displayName` | The public display name configured on the Instagram user's account. |
| `data.results[].bio` | The biography text displayed on the user's Instagram profile. |
| `data.results[].followersCount` | The total number of accounts following this profile. |
| `data.results[].isVerified` | Boolean flag indicating whether the account has a verified badge on Instagram. |
| `data.results[].profileUrl` | The direct web URL to the account's profile on Instagram. |
| `metadata.pagination.totalCount` | The total number of profile records matching the query filters. |

### Notes

- At least one search field (handle, displayName, or bio) must be provided; specifying multiple search fields requires all of them to match.
- Searches using an exact handle return at most one result and require an offset of 0, while displayName and bio queries can be paginated using limit (up to 100) and offset.
- Sort ordering supports followersCount, createdAt, and updatedAt with optional :asc or :desc qualifiers.
- To search for media content created by accounts instead of user profiles, use [oriane/instagram-posts-search](/apis/oriane/instagram-posts-search).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/instagram-profiles-search.json`](../../../catalog/models/oriane/instagram-profiles-search.json) · Store page: https://www.sandbase.ai/model/oriane/instagram-profiles-search
