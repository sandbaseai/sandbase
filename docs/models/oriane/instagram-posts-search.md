# Oriane Instagram Posts Search API: pricing, parameters and code examples

`oriane/instagram-posts-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.42 per run, depending on parameters · **Modes:** sync

Search Oriane's indexed Instagram posts, captions and engagement.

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
  -d '{"model": "oriane/instagram-posts-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/instagram-posts-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/instagram-posts-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/instagram-posts-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/oriane/instagram-posts-search` with the body above minus `model`.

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

Indexed Instagram posts/videos. Fields depend on projection: basic identity, default adds engagement rates and audience fields, full adds transcript and richer content fields. Includes profileUrl and postUrl when available.

### When to use

Search Oriane's indexed Instagram posts, captions and engagement. Platform is fixed to Instagram. Coverage and freshness depend on the existing index; this is not a complete live feed. Results include profileUrl; an empty result does not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Limit is at most 100 and defaults to 10; a default search (10 rows, default projection) costs up to 210 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/instagram-posts-search" \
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
      "totalViewsCount": 1012525,
      "totalInteractionsCount": 40289
    },
    "results": [
      {
        "id": "cnt_cb7cc6d14074d29ef87ec9f70533",
        "matchedQueries": [],
        "platform": "instagram",
        "profileHandle": "sebastianhardy_",
        "profileDisplayName": "Sebastian Hardy | AI Marketing",
        "format": "video",
        "caption": "Out of the box Claude can talk about a website but it can’t open one. These five change what it can physically do.\n \nPlaywright hands it a real browser, so i...",
        "captionLanguage": "en",
        "thumbnailMediaId": "med_8d98403a55ce165510a2ee372968",
        "publishedAt": "2026-09-17T22:20:05.000Z",
        "profileId": "prf_e72634d504bd71694a3f7d798742",
        "thumbnailMediaUrl": "https://oriane-contents.s3.us-east-1.amazonaws.com/instagram/DdZ62eCxqzk/thumbnail.webp",
        "viewsCount": 2362,
        "likesCount": 20,
        "sharesCount": 13,
        "commentsCount": 36,
        "interactionsCount": 69,
        "engagementRatePerViews": 2.9212531752751905,
        "engagementRatePerFollowers": 0.21978021978021978,
        "profileFollowersCount": 31395,
        "profileFollowingCount": 356,
        "profilePostsCount": 482,
        "mediaCount": 1,
        "duration": 42.955,
        "hashtags": [
          "#claudeai"
        ],
        "coAuthors": [],
        "mentions": [],
        "profileUrl": "https://www.instagram.com/sebastianhardy_/",
        "postUrl": null
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 5,
      "totalCount": 10
    },
    "executionTime": 64,
    "timestamp": 1790891529594
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/instagram-posts-search.json`](../../../catalog/models/oriane/instagram-posts-search.json) · Store page: https://www.sandbase.ai/model/oriane/instagram-posts-search
