# Oriane Youtube Posts Search API: pricing, parameters and code examples

`oriane/youtube-posts-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.42 per run, depending on parameters · **Modes:** sync

Search Oriane's indexed YouTube posts, captions and engagement.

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
  -d '{"model": "oriane/youtube-posts-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/youtube-posts-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/youtube-posts-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/youtube-posts-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/oriane/youtube-posts-search` with the body above minus `model`.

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

Indexed YouTube posts/videos. Fields depend on projection: basic identity, default adds engagement rates and audience fields, full adds transcript and richer content fields. Includes profileUrl and postUrl when available.

### When to use

Search Oriane's indexed YouTube posts, captions and engagement. Platform is fixed to YouTube. Coverage and freshness depend on the existing index; this is not a complete live feed. Results include profileUrl; an empty result does not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Limit is at most 100 and defaults to 10; a default search (10 rows, default projection) costs up to 210 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/youtube-posts-search" \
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
      "totalViewsCount": 1356582,
      "averageViewsCount": 123325.63636363637,
      "totalLikesCount": 24530,
      "averageLikesCount": 2044.1666666666667,
      "totalInteractionsCount": 26849,
      "averageInteractionsCount": 2237.4166666666665,
      "averageEngagementRatePerViews": 1.7786274401188529,
      "averageEngagementRatePerFollowers": 0.8693084575850508,
      "averageViewsRatePerFollowers": 55.358696715168996
    },
    "results": [
      {
        "id": "cnt_cdb0b29d2cabda52d60e675979bd",
        "matchedQueries": [],
        "platform": "youtube",
        "profileId": "prf_2a71b9e2c078dcad8ffd6f4b39e2",
        "profileHandle": "christitustech",
        "profileDisplayName": "Chris Titus Tech",
        "format": "video",
        "platformType": "video",
        "title": "Linux Got EAC V2, and It's Nothing Like Windows",
        "caption": "Fortnite on Linux? Hell has frozen over. EAC V2 is here, and its Linux implementation surprised me.\n\nI still dislike kernel-level anti-cheat, but in this vid...",
        "thumbnailMediaId": "med_d7820d497d492ef7c2820ff883a6",
        "thumbnailMediaUrl": "https://social-catalog-static.oriane.xyz/oriane-contents/youtube/dSduh2JvqYE/thumbnail.webp",
        "publishedAt": "2026-12-07T12:15:34.000Z",
        "viewsCount": 181106,
        "likesCount": 2941,
        "sharesCount": null,
        "commentsCount": 443,
        "interactionsCount": 3384,
        "profileFollowersCount": 782000,
        "mediaCount": 1,
        "hashtags": [
          "#linuxgaming"
        ],
        "mentions": [],
        "platformId": "dSduh2JvqYE",
        "profilePlatformId": "UCg6gPGh8HU2U01vaFCAsvmQ",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/youtube/christitustech/pfp.webp",
        "media": [
          {
            "type": "video",
            "duration": 1195,
            "caption": null,
            "onScreenText": [
              "· 21 min read"
            ],
            "transcript": "It's finally happened. Hell has frozen over. EAC v2 has come to Linux and it is weird. Like, I got to straight-up say it is not how it's implemented in Windo...",
            "transcriptSentimentPolarity": 0.16526615619659424,
            "transcriptSentimentPolarityConfidence": 0.7866191267967224,
            "tags": []
          }
        ],
        "profileEmails": [],
        "engagementRatePerViews": 1.8685189888794407,
        "engagementRatePerFollowers": 0.4327365728900256,
        "viewsRatePerFollowers": 23.15933503836317,
        "profileFollowingCount": null,
        "profilePostsCount": 734,
        "coAuthors": [],
        "profileBio": "Linux, Windows, open source, and software development. I build tools, break things, fix them, and show you what I learned.\n",
        "profileVerified": true,
        "locationPlatformId": null,
        "locationName": null,
        "locationAddress": null,
        "locationCity": null,
        "locationCitySource": null,
        "locationCityConfidence": null,
        "locationProvince": null,
        "locationProvinceSource": null,
        "locationProvinceConfidence": null,
        "locationCountry": null,
        "locationCountryCode": null,
        "locationCountrySource": null,
        "locationCountryConfidence": null,
        "locationCompleteAddress": null,
        "locationCoordinates": null,
        "locationCoordinatesSource": null,
        "locationCoordinatesConfidence": null,
        "profileLocationPlatformId": null,
        "profileLocationCompleteAddress": "United States",
        "profileLocationLatitude": null,
        "profileLocationLongitude": null,
        "audioPlatformId": null,
        "audioTitle": null,
        "audioAuthor": null,
        "audioType": null,
        "audioCopyrighted": null,
        "commentsGlobalSentimentPolarity": 0.001803890658573928,
        "commentsGlobalSentimentPolarityConfidence": 0.6914874440786845,
        "profileUrl": "https://www.youtube.com/@christitustech",
        "postUrl": "https://www.youtube.com/watch?v=dSduh2JvqYE"
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 5,
      "totalCount": 12
    },
    "executionTime": 186,
    "timestamp": 1796942102954
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-posts-search.json`](../../../catalog/models/oriane/youtube-posts-search.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-posts-search
