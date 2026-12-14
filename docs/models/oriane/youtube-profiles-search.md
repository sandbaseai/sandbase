# Oriane Youtube Profiles Search API: pricing, parameters and code examples

`oriane/youtube-profiles-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.42 per call · **Modes:** sync

Search Oriane's indexed YouTube profiles, bios and follower counts.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `output.data?.alexandria != nil ? 0.0 : (0.042 * Math.max(1.0, Math.min(200.0, (output.data?.data?.results != nil ? len(output.data.data.results) : (params.limit ?? 10)) * 1.0)))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/youtube-profiles-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/youtube-profiles-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/youtube-profiles-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/youtube-profiles-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/oriane/youtube-profiles-search` with the body above minus `model`.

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

This API searches an index of YouTube channel profiles using query filters such as handle, display name, or keywords in the bio. It returns matching channel records containing metadata like subscriber counts, video counts, verification status, and profile URLs, along with aggregate summary statistics. At least one search parameter must be provided to query the index.

### Use cases

- Find YouTube channels within a specific niche by searching keywords across channel bios.
- Resolve a YouTube handle to its platform channel ID, verification status, and profile URL.
- Discover creators by display name and rank them using subscriber count sorting.
- Analyze aggregate subscriber and video statistics for a group of channels matching query keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/youtube-profiles-search" \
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
      "averageFollowersCount": 15200000,
      "averageFollowingCount": null,
      "averageLikesCount": null,
      "averagePostsCount": 6213,
      "totalFollowersCount": 15200000,
      "totalFollowingCount": null,
      "totalLikesCount": null,
      "totalPostsCount": 6213
    },
    "results": [
      {
        "bio": "NASA's mission is to pioneer the future in space exploration, scientific discovery, and aeronautics research.\r\n\r\nTo do that, we have worked around the world—...",
        "bioLink": "https://nasa.gov",
        "displayName": "NASA",
        "followersCount": 15200000,
        "followingCount": null,
        "handle": "nasa",
        "id": "prf_8f60c2e1c94819faa0a9340baed1",
        "isPrivate": false,
        "isVerified": true,
        "likesCount": null,
        "locationCompleteAddress": null,
        "locationLatitude": null,
        "locationLongitude": null,
        "locationPlatformId": null,
        "platform": "youtube",
        "platformId": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "postsCount": 6213,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/youtube/nasa/pfp.webp",
        "profileUrl": "https://www.youtube.com/@nasa"
      }
    ]
  },
  "metadata": {
    "executionTime": 61,
    "pagination": {
      "limit": 10,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797263168786
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.averageFollowersCount` | The average subscriber count across all matching channels returned by the query. |
| `data.results[].handle` | The channel username or handle, matched case-insensitively without an @ symbol. |
| `data.results[].displayName` | The public display name or title of the YouTube channel. |
| `data.results[].bio` | The channel description text from the YouTube profile about section. |
| `data.results[].followersCount` | The total number of subscribers subscribed to the YouTube channel. |
| `data.results[].postsCount` | The total number of public videos published by the channel. |
| `data.results[].platformId` | The internal YouTube platform channel ID string starting with UC. |
| `data.results[].profileUrl` | The direct web URL to the YouTube channel page. |
| `metadata.pagination.totalCount` | The total number of matching profiles found in the index for the search parameters. |

### Notes

- Handle searches match without case sensitivity and ignore leading @ symbols; handle queries return at most one profile and require offset set to 0.
- When filtering by displayName or bio, results can be paginated using offset and limit, where limit must be an integer between 1 and 100.
- Multiple provided query fields must all match for a profile to be returned; queries return only existing indexed records.
- To retrieve an individual channel record directly by ID, use [oriane/youtube-profile-lookup](/apis/oriane/youtube-profile-lookup), or query uploaded videos with [oriane/youtube-posts-search](/apis/oriane/youtube-posts-search).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-profiles-search.json`](../../../catalog/models/oriane/youtube-profiles-search.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-profiles-search
