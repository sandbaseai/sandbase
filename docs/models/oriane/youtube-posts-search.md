# Oriane Youtube Posts Search API: pricing, parameters and code examples

`oriane/youtube-posts-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.42 per call · **Modes:** sync

Search Oriane's indexed YouTube posts, captions and engagement.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `output.data?.alexandria != nil ? 0.0 : (0.042 * Math.max(1.0, Math.min(200.0, (output.data?.data?.results != nil ? len(output.data.data.results) : (params.limit ?? 10)) * 1.0)))`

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

This API queries an indexed catalog of YouTube videos and posts by channel handle, caption keyword, or media format. It returns a list of matching post records with associated channel metadata, engagement statistics, and aggregate summary metrics. Requests require at least one search parameter, such as a handle or caption text.

### Use cases

- Retrieve historical video uploads and engagement metrics for a specific YouTube channel handle.
- Search for YouTube videos discussing specific topics by matching keywords in video captions.
- Filter a channel's published content by format to differentiate standard videos from live broadcasts.
- Calculate average view counts and interaction rates across a creator's indexed post catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/youtube-posts-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageEngagementRatePerFollowers": 0.052770933014354066,
      "averageEngagementRatePerViews": 1.802181580889515,
      "averageInteractionsCount": 8021.181818181818,
      "averageLikesCount": 8014.727272727273,
      "averageViewsCount": 443428.8181818182,
      "averageViewsRatePerFollowers": 2.9172948564593297,
      "totalInteractionsCount": 88233,
      "totalLikesCount": 88162,
      "totalViewsCount": 4877717
    },
    "results": [
      {
        "audioAuthor": null,
        "audioCopyrighted": null,
        "audioPlatformId": null,
        "audioTitle": null,
        "audioType": null,
        "caption": "We're sharing the first images from our newest space telescope. Come watch with us.\n\nNASA's Nancy Grace Roman Space Telescope lifted off on Aug. 30, 2026, to...",
        "coAuthors": [],
        "commentsCount": 0,
        "commentsGlobalSentimentPolarity": 0,
        "commentsGlobalSentimentPolarityConfidence": 0,
        "engagementRatePerFollowers": 0.1576578947368421,
        "engagementRatePerViews": 2.64191005996223,
        "format": "video",
        "hashtags": [],
        "id": "cnt_f96b363a2a027f8c1ade93c4ec57",
        "interactionsCount": 23964,
        "likesCount": 23964,
        "locationAddress": null,
        "locationCity": null,
        "locationCityConfidence": null,
        "locationCitySource": null,
        "locationCompleteAddress": null,
        "locationCoordinates": null,
        "locationCoordinatesConfidence": null,
        "locationCoordinatesSource": null,
        "locationCountry": null,
        "locationCountryCode": null,
        "locationCountryConfidence": null,
        "locationCountrySource": null,
        "locationName": null,
        "locationPlatformId": null,
        "locationProvince": null,
        "locationProvinceConfidence": null,
        "locationProvinceSource": null,
        "matchedQueries": [],
        "media": [
          {
            "caption": null,
            "duration": 2902,
            "onScreenText": null,
            "tags": [],
            "transcript": null,
            "transcriptSentimentPolarity": null,
            "transcriptSentimentPolarityConfidence": null,
            "type": "video"
          }
        ],
        "mediaCount": 1,
        "mentions": [],
        "platform": "youtube",
        "platformId": "sdqmf-ZuWJ4",
        "platformType": "live",
        "postUrl": "https://www.youtube.com/watch?v=sdqmf-ZuWJ4",
        "profileBio": "NASA's mission is to pioneer the future in space exploration, scientific discovery, and aeronautics research.\r\n\r\nTo do that, we have worked around the world—...",
        "profileDisplayName": "NASA",
        "profileEmails": [],
        "profileFollowersCount": 15200000,
        "profileFollowingCount": null,
        "profileHandle": "nasa",
        "profileId": "prf_8f60c2e1c94819faa0a9340baed1",
        "profileLocationCompleteAddress": null,
        "profileLocationLatitude": null,
        "profileLocationLongitude": null,
        "profileLocationPlatformId": null,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/youtube/nasa/pfp.webp",
        "profilePlatformId": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "profilePostsCount": 6213,
        "profileUrl": "https://www.youtube.com/@nasa",
        "profileVerified": true,
        "publishedAt": "2026-12-07T00:00:00.000Z",
        "sharesCount": null,
        "thumbnailMediaId": "med_98239999064f4fff023d7a82c5c6",
        "thumbnailMediaUrl": "https://social-catalog-static.oriane.xyz/oriane-contents/youtube/sdqmf-ZuWJ4/thumbnail.webp",
        "title": "First Images from NASA's Nancy Grace Roman Space Telescope (Official NASA Broadcast)",
        "viewsCount": 907071,
        "viewsRatePerFollowers": 5.967572368421052
      }
    ]
  },
  "metadata": {
    "executionTime": 96,
    "pagination": {
      "limit": 10,
      "offset": 0,
      "totalCount": 11
    },
    "timestamp": 1797263171603
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.totalViewsCount` | The cumulative number of views across all matching posts returned in the search. |
| `data.results[].caption` | The full description or caption text published with the YouTube video. |
| `data.results[].postUrl` | The direct web URL to watch the video on YouTube. |
| `data.results[].viewsCount` | The total view count recorded for the specific video. |
| `data.results[].engagementRatePerViews` | The percentage of viewers who interacted with the post relative to total views. |
| `data.results[].platformType` | The category of the YouTube upload, such as 'video' or 'live'. |
| `data.results[].publishedAt` | The publication date and time of the video in ISO 8601 UTC format. |
| `data.results[].media[].duration` | The runtime of the video asset measured in seconds. |
| `data.results[].profileFollowersCount` | The subscriber count of the publishing channel at the time the data was indexed. |

### Notes

- Queries require at least one filtering field, such as handle or caption; supplying multiple fields filters results to match all conditions simultaneously.
- Results are paginated using the limit parameter (1 to 100, default 10) and offset parameter (default 0).
- Searches query an existing catalog rather than a live YouTube feed; unmatched queries return empty results without triggering an ingestion run.
- For direct channel data or single-item retrieval, use [oriane/youtube-profiles-search](/apis/oriane/youtube-profiles-search) or [oriane/youtube-video-lookup](/apis/oriane/youtube-video-lookup).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-posts-search.json`](../../../catalog/models/oriane/youtube-posts-search.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-posts-search
