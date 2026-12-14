# Influencers.club Youtube Creator Enrich API: pricing, parameters and code examples

`influencers-club/youtube-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Enrich by handle profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/youtube-creator-enrich", "url": "https://www.youtube.com/@mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/youtube-creator-enrich', {'url': 'https://www.youtube.com/@mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/youtube-creator-enrich", {
  "url": "https://www.youtube.com/@mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/youtube-creator-enrich", sandbase.Params{
	"url": "https://www.youtube.com/@mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/youtube-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

This API retrieves detailed profile, demographic, and channel performance data for a YouTube creator using their canonical channel URL. It accepts a profile URL alongside an optional parameter to filter for available email addresses. The response delivers subscriber counts, engagement metrics, contact emails, and detected cross-platform social links.

### Use cases

- Retrieve verified business contact emails and validate email status for YouTube creators.
- Assess channel performance by analyzing average views, average likes, and overall engagement percentage.
- Verify cross-platform creator accounts across Instagram, TikTok, and Twitter.
- Audit channel demographic estimates including estimated creator age ranges, gender, and speaking language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/youtube-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/@mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "age_group": {
      "max": 33,
      "min": 25
    },
    "creator_has": {
      "instagram": true,
      "tiktok": true,
      "twitter": true,
      "youtube": true
    },
    "email": "business@mkbhd.com",
    "email_status": "valid",
    "email_type": "role_based_email",
    "first_name": "@mkbhd",
    "gender": "male",
    "has_brand_deals": true,
    "has_link_in_bio": false,
    "instagram_link": null,
    "is_business": false,
    "is_creator": true,
    "links_in_bio": [
      "http://youtube.com/MKBHD"
    ],
    "location": "New York City, New York, United States",
    "other_links": [
      "https://twitter.com/MKBHD/status/2012284040762490899/video/1"
    ],
    "speaking_language": "en",
    "tiktok_link": null,
    "twitter_link": null,
    "youtube": {
      "avg_comments": 6232.54,
      "avg_likes": 121896.36,
      "avg_views": 7052640.14,
      "country": "United States",
      "custom_url": "@mkbhd",
      "description": "MKBHD: Quality Tech Videos | YouTuber | Geek | Consumer Electronics | Tech Head | Internet Personality!\n\nbusiness@MKBHD.com\n\nNYC",
      "engagement_percent": 2.59,
      "exists": true,
      "first_name": "@mkbhd",
      "has_community_posts": true,
      "has_paid_partnership": true,
      "has_shorts": true,
      "id": "UCBJycsmduvYEL83R_U4JriQ",
      "is_monetization_enabled": false,
      "is_verified": true,
      "language_code": [
        "en"
      ],
      "link": "https://www.youtube.com/@mkbhd",
      "links_in_bio": [],
      "location": "United States",
      "made_for_kids": false,
      "moderate_comments": false,
      "most_recent_post_date": "2026-12-09",
      "niche_class": [],
      "privacy_status": "public",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/2gdg09upwpqrjM_WLsCFT_R5uvzcUZC2jLx3dNiT9a5mhVf0eTozX_jMhv8jFCXobgyxFGv4FZpeL-cexHT7Bz1E6bQcyJUoiP3vN8eKzbSh...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/oBuVzkNswH-nuzk4HNf8Sp_a6GRonS4l1HKFqzK-QlmJ0lX1RF0GF5OnMcVgfNPaoSfncC_FYCK9QrJxGsGp5e8Gstfc-OTpBH13mRi_h_FA...",
      "published_at": "2008-03-21",
      "related_playlist_id": "UUBJycsmduvYEL83R_U4JriQ",
      "streamer": false,
      "subscriber_count": 21500000,
      "title": "Marques Brownlee",
      "unsubscribed_trailer_id": "m4sSThxGQL4",
      "uses_link_in_bio": false,
      "video_count": 1873,
      "view_count": 5956191901
    },
    "youtube_link": "https://www.youtube.com/channel/UCBJycsmduvYEL83R_U4JriQ"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | The contact email address associated with the creator. |
| `result.creator_has` | Object containing boolean flags indicating whether profiles exist on other platforms such as Instagram, TikTok, and Twitter. |
| `result.age_group.min` | The estimated lower bound of the creator's age in years. |
| `result.youtube.id` | The unique canonical YouTube channel identifier string. |
| `result.youtube.subscriber_count` | Total number of subscribers subscribed to the YouTube channel. |
| `result.youtube.avg_views` | Average number of views received per video. |
| `result.youtube.engagement_percent` | The channel's average engagement rate expressed as a percentage. |
| `result.youtube.published_at` | The channel creation date formatted as YYYY-MM-DD. |
| `result.links_in_bio[]` | An array of external URLs extracted from the creator's profile description. |

### Notes

- The url parameter requires a canonical YouTube channel URL (e.g., https://www.youtube.com/@handle); shortened URLs are not supported.
- External social links and optional metadata fields may return null or empty arrays when data is absent.
- To look up related social handles without full demographic and channel enrichment, use [influencers-club/youtube-connected-socials](/apis/influencers-club/youtube-connected-socials).
- To fetch individual video content and metrics for a channel, use [influencers-club/youtube-creator-posts](/apis/influencers-club/youtube-creator-posts).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/youtube-creator-enrich.json`](../../../catalog/models/influencers-club/youtube-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/youtube-creator-enrich
