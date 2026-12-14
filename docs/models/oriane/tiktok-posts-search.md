# Oriane Tiktok Posts Search API: pricing, parameters and code examples

`oriane/tiktok-posts-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.42 per run, depending on parameters · **Modes:** sync

Search Oriane's indexed TikTok posts, captions and engagement.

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
  -d '{"model": "oriane/tiktok-posts-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/tiktok-posts-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/tiktok-posts-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/tiktok-posts-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/oriane/tiktok-posts-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Comma-separated sort fields with optional :asc or :desc. Profiles: followersCount, createdAt, updatedAt. Posts: viewsCount, likesCount, sharesCount, commentsCount, interactionsCount, engagementRatePerViews,…  |
| `limit` | number |  | Maximum rows, 1 to 100, default 10. Each returned row is charged; the call reserves limit times the row price before it runs.  |
| `format` | string |  | Only return posts of this format: video, carousel (multi-image posts) or image (single-image posts).  |
| `handle` | string |  | Account username to match exactly, for example mrbeast. A leading @ is optional; usernames are matched without regard to case. Provide this or another search field; multiple fields must all match.  |
| `offset` | number |  | Result offset, default 0.  |
| `caption` | string |  | Text to match in the caption. Provide this or another search field; multiple fields must all match.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |
| `aiSearchAnchor` | string |  | Anchor from the first visual search page, required for subsequent pages.  |

## Details

Indexed TikTok posts/videos. Fields depend on projection: basic identity, default adds engagement rates and audience fields, full adds transcript and richer content fields. Includes profileUrl and postUrl when available.

### When to use

Search Oriane's indexed TikTok posts, captions and engagement. Platform is fixed to TikTok. Coverage and freshness depend on the existing index; this is not a complete live feed. Results include profileUrl; an empty result does not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Limit is at most 100 and defaults to 10; a default search (10 rows, default projection) costs up to 210 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/tiktok-posts-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | No | Account username to match exactly, for example mrbeast. A leading @ is optional; usernames are matched without regard to case. Provide this or another search field; multiple fields must all match. |
| `caption` | string | No | Text to match in the caption. Provide this or another search field; multiple fields must all match. |
| `format` | string | No | Only return posts of this format: video, carousel (multi-image posts) or image (single-image posts). |
| `limit` | number | No | Maximum rows, 1 to 100, default 10. Each returned row is charged; the call reserves limit times the row price before it runs. |
| `offset` | number | No | Result offset, default 0. |
| `sort` | string | No | Comma-separated sort fields with optional :asc or :desc. Profiles: followersCount, createdAt, updatedAt. Posts: viewsCount, likesCount, sharesCount, commentsCount, interactionsCount, engagementRatePerViews, engagementRatePerFollowers, profileFollowersCount, publishedAt, visualSimilarity, transcriptRelevance. |
| `aiSearchAnchor` | string | No | Anchor from the first visual search page, required for subsequent pages. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "totalViewsCount": 85931,
      "totalInteractionsCount": 5675
    },
    "results": [
      {
        "id": "cnt_65e518990aaae5a19ece1ee7b7de",
        "matchedQueries": [],
        "platform": "tiktok",
        "profileHandle": "jackroberts____",
        "profileDisplayName": "jackroberts____",
        "format": "video",
        "caption": "Out of the box, Claude is working blind. No web, no browser, no current docs. Firecrawl gives it the open internet. Playwright hands it your actual browser. ...",
        "captionLanguage": "en",
        "thumbnailMediaId": "med_e019d7ae306688c33da646e41aaa",
        "publishedAt": "2026-09-09T15:43:42.000Z",
        "profileId": "prf_101529472b339e84efa2c879150a",
        "thumbnailMediaUrl": "https://oriane-contents.s3.us-east-1.amazonaws.com/tiktok/7683561834221145376/thumbnail.webp",
        "viewsCount": 36100,
        "likesCount": 1458,
        "sharesCount": 327,
        "commentsCount": 2,
        "interactionsCount": 1787,
        "engagementRatePerViews": 4.950138504155125,
        "engagementRatePerFollowers": 3.124125874125874,
        "profileFollowersCount": 57200,
        "profileFollowingCount": 49,
        "profilePostsCount": 276,
        "mediaCount": 1,
        "duration": 38,
        "hashtags": [
          "#claudecode"
        ],
        "coAuthors": [],
        "mentions": [],
        "profileUrl": "https://www.tiktok.com/@jackroberts____",
        "postUrl": null
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 5,
      "totalCount": 3
    },
    "executionTime": 63,
    "timestamp": 1790891570818
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/tiktok-posts-search.json`](../../../catalog/models/oriane/tiktok-posts-search.json) · Store page: https://www.sandbase.ai/model/oriane/tiktok-posts-search
