# Oriane Tiktok Profiles Search API: pricing, parameters and code examples

`oriane/tiktok-profiles-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.42 per call · **Modes:** sync

Search Oriane's indexed TikTok profiles, bios and follower counts.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `output.data?.alexandria != nil ? 0.0 : (0.042 * Math.max(1.0, Math.min(200.0, (output.data?.data?.results != nil ? len(output.data.data.results) : (params.limit ?? 10)) * 1.0)))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/tiktok-profiles-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/tiktok-profiles-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/tiktok-profiles-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/tiktok-profiles-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/oriane/tiktok-profiles-search` with the body above minus `model`.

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

Oriane Tiktok Profiles Search queries an indexed database of TikTok accounts by handle, display name, or bio text. It returns account metadata, engagement counts, and aggregate metrics for the matching profiles. Requests require at least one search field such as handle, displayName, or bio.

### Use cases

- Locate a specific TikTok account by username to retrieve follower counts and profile links.
- Find creator profiles matching specific niche keywords in their bio or display name.
- Aggregate audience reach metrics across multiple TikTok accounts matching a search pattern.
- Identify verified TikTok profiles within a specific industry or topic area.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/tiktok-profiles-search" \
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
      "averageFollowersCount": 2655539,
      "averageFollowingCount": 23,
      "averageLikesCount": 13231079,
      "averagePostsCount": 73,
      "totalFollowersCount": 2655539,
      "totalFollowingCount": 23,
      "totalLikesCount": 13231079,
      "totalPostsCount": 73
    },
    "results": [
      {
        "bio": "Making the seemingly impossible, possible.✨",
        "bioLink": "https://go.nasa.gov/RomanPixels",
        "displayName": "NASA",
        "followersCount": 2655539,
        "followingCount": 23,
        "handle": "nasa",
        "id": "prf_12f66ba2325eed3c9b60dcda4a5a",
        "isPrivate": false,
        "isVerified": true,
        "likesCount": 13231079,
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
    "executionTime": 81,
    "pagination": {
      "limit": 10,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797263167555
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.totalFollowersCount` | Combined total number of followers across all profiles matched by the query. |
| `data.aggregations.averageLikesCount` | Average number of total likes across the profiles matched by the query. |
| `data.results[].handle` | TikTok username without the leading @ symbol. |
| `data.results[].displayName` | Public display name of the TikTok profile. |
| `data.results[].followersCount` | Total count of accounts following this profile. |
| `data.results[].isVerified` | Boolean indicating whether the TikTok account has a verified badge. |
| `data.results[].profileUrl` | Direct canonical URL pointing to the user's TikTok profile page. |
| `data.results[].postsCount` | Total number of videos published by the account. |
| `metadata.pagination.totalCount` | Total number of matching profiles found in the index for the search criteria. |

### Notes

- The handle search performs an exact, case-insensitive match returning at most one profile, and requires offset to be set to 0.
- Results reflect pre-indexed data; searches that yield zero matches do not trigger background ingestion or index updates.
- Pagination is controlled using limit (maximum of 100, default 10) and offset for displayName or bio queries.
- For direct account fetches without keyword matching, use [oriane/tiktok-profile-lookup](/apis/oriane/tiktok-profile-lookup), or find content using [oriane/tiktok-posts-search](/apis/oriane/tiktok-posts-search).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/tiktok-profiles-search.json`](../../../catalog/models/oriane/tiktok-profiles-search.json) · Store page: https://www.sandbase.ai/model/oriane/tiktok-profiles-search
