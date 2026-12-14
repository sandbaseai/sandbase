# Oriane Tiktok Profiles Search API: pricing, parameters and code examples

`oriane/tiktok-profiles-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.42 per run, depending on parameters · **Modes:** sync

Search Oriane's indexed TikTok profiles, bios and follower counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| defaults | 0.42 |

Formula: `0.042 * Math.max(1.0, Math.min(200.0, (params.limit ?? 10) * 1.0))`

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

Indexed TikTok profiles. Fields depend on projection: basic identity, default adds bio, account counts and location, full adds language, public email and timestamps. Includes profileUrl.

### When to use

Search Oriane's indexed TikTok profiles, bios and follower counts. Platform is fixed to TikTok. Coverage and freshness depend on the existing index; this is not a complete live feed. Results include profileUrl; an empty result does not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Limit is at most 100 and defaults to 10; a default search (10 rows, default projection) costs up to 210 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/tiktok-profiles-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "totalFollowersCount": 141200000,
      "averageFollowersCount": 141200000,
      "totalFollowingCount": 355,
      "averageFollowingCount": 355,
      "totalPostsCount": 474,
      "averagePostsCount": 474,
      "totalLikesCount": 1500000000,
      "averageLikesCount": 1500000000
    },
    "results": [
      {
        "id": "prf_6ecc76267ab86ae0b3b76390ff6e",
        "platform": "tiktok",
        "handle": "mrbeast",
        "displayName": "MrBeast",
        "followersCount": 141200000,
        "platformId": "6614519312189947909",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/tiktok/mrbeast/pfp.webp",
        "bio": "Checkout My New Book!👇",
        "bioLink": "http://themostdangerousgames.com",
        "isPrivate": false,
        "isVerified": true,
        "postsCount": 474,
        "likesCount": 1500000000,
        "followingCount": 355,
        "locationPlatformId": null,
        "locationCompleteAddress": null,
        "locationLatitude": null,
        "locationLongitude": null,
        "profileUrl": "https://www.tiktok.com/@mrbeast"
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 1,
      "totalCount": 1
    },
    "executionTime": 46,
    "timestamp": 1794212660445
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/tiktok-profiles-search.json`](../../../catalog/models/oriane/tiktok-profiles-search.json) · Store page: https://www.sandbase.ai/model/oriane/tiktok-profiles-search
