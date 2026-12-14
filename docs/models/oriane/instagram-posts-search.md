# Oriane Instagram Posts Search API: pricing, parameters and code examples

`oriane/instagram-posts-search` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.42 per call · **Modes:** sync

Search Oriane's indexed Instagram posts, captions and engagement.

## Pricing

- Depends on parameters (`params.limit`).

Formula: `output.data?.alexandria != nil ? 0.0 : (0.042 * Math.max(1.0, Math.min(200.0, (output.data?.data?.results != nil ? len(output.data.data.results) : (params.limit ?? 10)) * 1.0)))`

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

Oriane Instagram Posts Search queries an indexed database of Instagram posts, reels, and carousels. It accepts search parameters such as handle, caption keywords, format, and sorting options, requiring at least one search field to execute. Results include post captions, engagement metrics, media objects, author profile information, and aggregate performance stats.

### Use cases

- Retrieve historical posts and engagement metrics for a specific Instagram account.
- Monitor mentions or topics across indexed Instagram captions.
- Filter an account's feed specifically for video reels, carousels, or single-image posts.
- Analyze overall account performance through aggregate likes, views, and average engagement rates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/instagram-posts-search" \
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
      "averageEngagementRatePerFollowers": 0.5349869624185901,
      "averageEngagementRatePerViews": 3.469086391454468,
      "averageInteractionsCount": 533346.1764705882,
      "averageLikesCount": 503474.07843137253,
      "averageViewsCount": 11054615.336842105,
      "averageViewsRatePerFollowers": 10.593841361833512,
      "totalInteractionsCount": 81601965,
      "totalLikesCount": 77031534,
      "totalViewsCount": 1050188457
    },
    "results": [
      {
        "audioAuthor": "nasa",
        "audioCopyrighted": false,
        "audioPlatformId": "29081660021536145",
        "audioTitle": "Original audio",
        "audioType": "original",
        "caption": "In 2026, we sent four astronauts around the Moon, announced 25 missions to the Moon Base, flew our experimental X-59 plane over 40 times, and much, much more...",
        "coAuthors": [
          {
            "id": "prf_d55ddb199bc2ae07e194672104fb",
            "platformId": "79712351002",
            "profileHandle": "nasaadmin"
          }
        ],
        "commentsCount": 518,
        "commentsGlobalSentimentPolarity": 0,
        "commentsGlobalSentimentPolarityConfidence": 0,
        "engagementRatePerFollowers": 0.09348078120221225,
        "engagementRatePerViews": 4.181249654317272,
        "format": "video",
        "hashtags": [
          "#2026recap"
        ],
        "id": "cnt_78a5219f2135502a846fc0687d4e",
        "interactionsCount": 97521,
        "likesCount": 97003,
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
            "duration": 73.279,
            "onScreenText": [
              "IN AMERICA'S 250TH YEAR"
            ],
            "tags": [],
            "transcript": null,
            "transcriptSentimentPolarity": null,
            "transcriptSentimentPolarityConfidence": null,
            "type": "video"
          }
        ],
        "mediaCount": 1,
        "mentions": [],
        "platform": "instagram",
        "platformId": "Dg0iHhQK_Q9",
        "platformType": "reel",
        "postUrl": "https://www.instagram.com/p/Dg0iHhQK_Q9/",
        "profileBio": "Making the seemingly impossible, possible. ✨",
        "profileDisplayName": "NASA",
        "profileEmails": [
          "public-inquiries@hq.nasa.gov"
        ],
        "profileFollowersCount": 104321978,
        "profileFollowingCount": 92,
        "profileHandle": "nasa",
        "profileId": "prf_da1e2ecfcff9e7db83435e4c470b",
        "profileLocationCompleteAddress": null,
        "profileLocationLatitude": 0,
        "profileLocationLongitude": 0,
        "profileLocationPlatformId": "54971236771",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/instagram/nasa/pfp.webp",
        "profilePlatformId": "528817151",
        "profilePostsCount": 4927,
        "profileUrl": "https://www.instagram.com/nasa/",
        "profileVerified": true,
        "publishedAt": "2026-12-11T19:58:22.000Z",
        "sharesCount": null,
        "thumbnailMediaId": "med_1c6a9e18211fae408b5b3f0fdcc0",
        "thumbnailMediaUrl": "https://social-catalog-static.oriane.xyz/oriane-contents/instagram/Dg0iHhQK_Q9/thumbnail.webp",
        "title": null,
        "viewsCount": 2332341,
        "viewsRatePerFollowers": 2.2357139355620728
      }
    ]
  },
  "metadata": {
    "executionTime": 135,
    "pagination": {
      "limit": 10,
      "offset": 0,
      "totalCount": 153
    },
    "timestamp": 1797263166258
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.averageEngagementRatePerFollowers` | The average percentage engagement rate relative to follower count across the matching posts. |
| `data.aggregations.totalViewsCount` | The cumulative number of views across all matching posts in the aggregated set. |
| `data.results[].id` | The internal Oriane identifier for the indexed post content, prefixed with 'cnt_'. |
| `data.results[].platformId` | The Instagram shortcode or platform identifier for the post. |
| `data.results[].postUrl` | The direct URL to the post on Instagram. |
| `data.results[].format` | The media format of the post, such as 'video', 'image', or 'carousel'. |
| `data.results[].engagementRatePerViews` | The post's engagement rate calculated as total interactions divided by total views. |
| `data.results[].media[].duration` | The length of the media file in seconds, populated for video formats and null for static images. |
| `data.results[].media[].onScreenText` | An array of text strings detected visually within the post media. |
| `data.results[].publishedAt` | The ISO 8601 UTC timestamp indicating when the post was published to Instagram. |

### Notes

- Results reflect Oriane's pre-indexed database; empty search results do not trigger automatic live crawling or ingestion.
- The 'limit' parameter accepts values between 1 and 100 with a default of 10, and pagination is controlled via 'offset'.
- Selecting higher 'projection' tiers ('basic', 'default', or 'full') unlocks richer metadata such as engagement rates, audience details, or transcripts.
- To find creator accounts instead of individual posts, use the [oriane/instagram-profiles-search](/apis/oriane/instagram-profiles-search) API.
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.042 per row returned, up to 200 per call ($8.4). Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/instagram-posts-search.json`](../../../catalog/models/oriane/instagram-posts-search.json) · Store page: https://www.sandbase.ai/model/oriane/instagram-posts-search
