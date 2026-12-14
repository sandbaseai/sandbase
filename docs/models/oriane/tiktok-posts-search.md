# Oriane Tiktok Posts Search API: pricing, parameters and code examples

`oriane/tiktok-posts-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.42 per call · **Modes:** sync

Search Oriane's indexed TikTok posts, captions and engagement.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `output.data?.alexandria != nil ? 0.0 : (0.042 * Math.max(1.0, Math.min(200.0, (output.data?.data?.results != nil ? len(output.data.data.results) : (params.limit ?? 10)) * 1.0)))`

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

Oriane Tiktok Posts Search queries an indexed database of TikTok posts, video metadata, captions, and engagement statistics. Requests require at least one filter criterion, such as an account handle or caption text. Response detail varies by the selected projection level, scaling from basic identity data to full transcripts and sentiment scores.

### Use cases

- Retrieve historical TikTok video metrics and captions for a specific creator handle.
- Search indexed TikTok posts containing specific keyword terms within their captions.
- Filter TikTok content by format type, such as standard videos, single images, or multi-image carousels.
- Analyze engagement metrics and sentiment scores across an account's indexed video catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/tiktok-posts-search" \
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
      "averageEngagementRatePerFollowers": 5.834362166153002,
      "averageEngagementRatePerViews": 7.509444262719551,
      "averageInteractionsCount": 111695.88888888889,
      "averageLikesCount": 105127.8253968254,
      "averageViewsCount": 1173022.2222222222,
      "averageViewsRatePerFollowers": 61.429932136200854,
      "totalInteractionsCount": 7036841,
      "totalLikesCount": 6623053,
      "totalViewsCount": 73900400
    },
    "results": [
      {
        "audioAuthor": "NASA",
        "audioCopyrighted": true,
        "audioPlatformId": "7718139785289812750",
        "audioTitle": "original sound - NASA",
        "audioType": "licensed",
        "caption": "Another huge week of discovery and progress at @NASA!    🌌 NASA’s Nancy Grace Roman telescope reveals its first images 🇮🇹 NASA and Italy team up on a lunar h...",
        "coAuthors": [],
        "commentsCount": 1084,
        "commentsGlobalSentimentPolarity": 0.2187952702905628,
        "commentsGlobalSentimentPolarityConfidence": 0.8484272166103747,
        "engagementRatePerFollowers": 1.2050284330224486,
        "engagementRatePerViews": 6.531945294958155,
        "format": "video",
        "hashtags": [],
        "id": "cnt_38fa07c85483e684c9b75e5abb48",
        "interactionsCount": 32000,
        "likesCount": 29700,
        "locationAddress": null,
        "locationCity": null,
        "locationCityConfidence": null,
        "locationCitySource": null,
        "locationCompleteAddress": "United States",
        "locationCoordinates": null,
        "locationCoordinatesConfidence": null,
        "locationCoordinatesSource": null,
        "locationCountry": "United States",
        "locationCountryCode": "US",
        "locationCountryConfidence": null,
        "locationCountrySource": "platform",
        "locationName": null,
        "locationPlatformId": null,
        "locationProvince": null,
        "locationProvinceConfidence": null,
        "locationProvinceSource": null,
        "matchedQueries": [],
        "media": [
          {
            "caption": null,
            "duration": 111,
            "onScreenText": [
              "A BREATHTAKING NEW"
            ],
            "tags": [],
            "transcript": "A breathtaking new view of the universe, a future home on the moon, and another giant rocket preparing to roll. Here's what's new in your NASA Minute. A new ...",
            "transcriptSentimentPolarity": 0.6921472549438477,
            "transcriptSentimentPolarityConfidence": 0.6952435374259949,
            "type": "video"
          }
        ],
        "mediaCount": 1,
        "mentions": [],
        "platform": "tiktok",
        "platformId": "7718139637323058445",
        "platformType": "video",
        "postUrl": "https://www.tiktok.com/@nasa/video/7718139637323058445",
        "profileBio": "Making the seemingly impossible, possible.✨",
        "profileDisplayName": "NASA",
        "profileEmails": [],
        "profileFollowersCount": 2655539,
        "profileFollowingCount": 23,
        "profileHandle": "nasa",
        "profileId": "prf_12f66ba2325eed3c9b60dcda4a5a",
        "profileLocationCompleteAddress": null,
        "profileLocationLatitude": null,
        "profileLocationLongitude": null,
        "profileLocationPlatformId": null,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/tiktok/nasa/pfp.webp",
        "profilePlatformId": "7664638705177150477",
        "profilePostsCount": 73,
        "profileUrl": "https://www.tiktok.com/@nasa",
        "profileVerified": true,
        "publishedAt": "2026-12-11T20:04:15.000Z",
        "sharesCount": 1216,
        "thumbnailMediaId": "med_a8c070ba1c489ac7a6f69bd3194f",
        "thumbnailMediaUrl": "https://social-catalog-static.oriane.xyz/oriane-contents/tiktok/7718139637323058445/thumbnail.webp",
        "title": null,
        "viewsCount": 489900,
        "viewsRatePerFollowers": 18.448232166803045
      }
    ]
  },
  "metadata": {
    "executionTime": 120,
    "pagination": {
      "limit": 10,
      "offset": 0,
      "totalCount": 63
    },
    "timestamp": 1797263167945
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.averageEngagementRatePerViews` | The average engagement rate calculated as a percentage of total views across the returned posts. |
| `data.aggregations.totalViewsCount` | The cumulative view count for all posts matching the search query. |
| `data.results[].id` | The unique internal identifier for the indexed post record. |
| `data.results[].postUrl` | The direct web URL to the post on TikTok. |
| `data.results[].format` | The media format of the post, such as video or carousel. |
| `data.results[].publishedAt` | The ISO 8601 UTC timestamp indicating when the post was published. |
| `data.results[].viewsCount` | The total number of views recorded for the individual post. |
| `data.results[].media[].transcript` | The transcribed speech text extracted from the post's audio track. |
| `data.results[].commentsGlobalSentimentPolarity` | The sentiment polarity score of post comments ranging from -1.0 (negative) to 1.0 (positive). |
| `data.results[].profileFollowersCount` | The total follower count of the publishing profile at the time of indexing. |

### Notes

- At least one filter field such as `handle` or `caption` must be supplied; providing multiple search fields requires all conditions to match.
- Results reflect the vendor's pre-indexed database rather than a live platform feed, and empty search results do not trigger automatic account ingestion.
- Pagination is controlled using `limit` (between 1 and 100, default 10) and `offset` (default 0).
- To find creator accounts rather than individual posts, use [Oriane Tiktok Profiles Search](/apis/oriane/tiktok-profiles-search) or look up a specific user via [Oriane Tiktok Profile Lookup](/apis/oriane/tiktok-profile-lookup).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/tiktok-posts-search.json`](../../../catalog/models/oriane/tiktok-posts-search.json) · Store page: https://www.sandbase.ai/model/oriane/tiktok-posts-search
