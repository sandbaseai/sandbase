# Oriane Youtube Video Lookup API: pricing, parameters and code examples

`oriane/youtube-video-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.084 per call · **Modes:** sync

Resolve a canonical YouTube post/video URL against Oriane's index.

## Pricing

- **$0.084 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/youtube-video-lookup", "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/youtube-video-lookup', {'url': 'https://www.youtube.com/watch?v=jNQXAC9IVRw'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/youtube-video-lookup", {
  "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/youtube-video-lookup", sandbase.Params{
	"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
})
```

Same call via the path form: `POST /v1/api/oriane/youtube-video-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube watch?v=, /shorts/, /live/, /post/ or youtu.be/ URL. Other short links are unsupported.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

Indexed YouTube posts/videos. Fields depend on projection: basic identity, default adds engagement rates and audience fields, full adds transcript and richer content fields. Includes profileUrl and postUrl when available.

### When to use

Resolve a canonical YouTube post/video URL against Oriane's index. YouTube uses the video, Short or community post ID. Empty results do not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. A lookup returns at most one row, so a default lookup costs up to 21 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/youtube-video-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube watch?v=, /shorts/, /live/, /post/ or youtu.be/ URL. Other short links are unsupported. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "totalViewsCount": 9253534,
      "averageViewsCount": 9253534,
      "totalLikesCount": 229883,
      "averageLikesCount": 229883,
      "totalInteractionsCount": 239883,
      "averageInteractionsCount": 239883,
      "averageEngagementRatePerViews": 2.592339315984574,
      "averageEngagementRatePerFollowers": 0.045691999999999997,
      "averageViewsRatePerFollowers": 1.7625779047619048
    },
    "results": [
      {
        "id": "cnt_612a0ef33ec5b089faf444a4819a",
        "matchedQueries": [],
        "platform": "youtube",
        "profileId": "prf_3fa3451ed320672bb7b9a41091f2",
        "profileHandle": "mrbeast",
        "profileDisplayName": "MrBeast",
        "format": "video",
        "platformType": "short",
        "title": "Angry Birds in Real Life",
        "caption": "GET YOUR TICKETS NOW. MOVIE IN THEATERS DECEMBER 23RD",
        "thumbnailMediaId": "med_ee5b8ba36f3699af3670b37a3722",
        "thumbnailMediaUrl": "https://social-catalog-static.oriane.xyz/oriane-contents/youtube/34zsuyQn_W0/thumbnail.webp",
        "publishedAt": "2026-12-04T17:00:54.000Z",
        "viewsCount": 9253534,
        "likesCount": 229883,
        "sharesCount": null,
        "commentsCount": 10000,
        "interactionsCount": 239883,
        "profileFollowersCount": 525000000,
        "mediaCount": 1,
        "hashtags": [],
        "mentions": [],
        "platformId": "34zsuyQn_W0",
        "profilePlatformId": "UCX6OQ3DkcsbYNE6H8uQQuVA",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/youtube/mrbeast/pfp.webp",
        "media": [
          {
            "type": "video",
            "duration": 56,
            "caption": null,
            "onScreenText": [
              "彩临"
            ],
            "transcript": "ANGRY BIRDS IN REAL LIFE. OH, LET'S GO. ONE FOR ONE. BUT now you have the harder tower. Oh, here he goes. Oh. Oh, he missed. MY TURN. OH, DIRECT. THERE'S STI...",
            "transcriptSentimentPolarity": 0.49758702516555786,
            "transcriptSentimentPolarityConfidence": 0.5783416032791138,
            "tags": []
          }
        ],
        "profileEmails": [],
        "engagementRatePerViews": 2.592339315984574,
        "engagementRatePerFollowers": 0.045691999999999997,
        "viewsRatePerFollowers": 1.7625779047619048,
        "profileFollowingCount": null,
        "profilePostsCount": 1011,
        "coAuthors": [],
        "profileBio": "SUBSCRIBE FOR A COOKIE!\nNew MrBeast or MrBeast Gaming video every single Saturday at noon eastern time!\nAccomplishments:\n- Raised $20,000,000 To Plant 20,000...",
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
        "commentsGlobalSentimentPolarity": 0.3388210113134944,
        "commentsGlobalSentimentPolarityConfidence": 0.7684214692498659,
        "profileUrl": "https://www.youtube.com/@mrbeast",
        "postUrl": "https://www.youtube.com/shorts/34zsuyQn_W0"
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 1,
      "totalCount": 1
    },
    "executionTime": 138,
    "timestamp": 1796942103173
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-video-lookup.json`](../../../catalog/models/oriane/youtube-video-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-video-lookup
