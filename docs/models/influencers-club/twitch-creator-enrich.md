# Influencers.club Twitch Creator Enrich API: pricing, parameters and code examples

`influencers-club/twitch-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/twitch-creator-enrich", "url": "https://www.twitch.tv/ninja"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/twitch-creator-enrich', {'url': 'https://www.twitch.tv/ninja'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/twitch-creator-enrich", {
  "url": "https://www.twitch.tv/ninja"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/twitch-creator-enrich", sandbase.Params{
	"url": "https://www.twitch.tv/ninja",
})
```

Same call via the path form: `POST /v1/api/influencers-club/twitch-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Twitch profile URL, such as https://www.twitch.tv/ninja. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

The Influencers.club Twitch Creator Enrich API returns demographic information, contact details, and channel metadata for a specific Twitch streamer. It requires a canonical Twitch channel URL and accepts an optional parameter to mandate the presence of an email address. The response contains enriched attributes such as follower counts, bio links, channel panels, and associated social media accounts.

### Use cases

- Verify streamer follower counts and partner status for sponsorship vetting.
- Retrieve verified business contact emails and outreach details for Twitch talent.
- Map cross-platform handles linked across a creator's Twitch profile and panels.
- Analyze channel metadata and outbound links found in stream panel descriptions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/twitch-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.twitch.tv/ninja"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Twitch profile URL, such as https://www.twitch.tv/ninja. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "age_group": {
      "max": 30,
      "min": 22
    },
    "creator_has": {
      "instagram": true,
      "tiktok": true,
      "twitch": true,
      "twitter": true,
      "youtube": true
    },
    "email": "business@teamninja.com",
    "email_status": "valid",
    "email_type": "role_based_email",
    "first_name": "Ninja",
    "gender": "male",
    "has_brand_deals": true,
    "has_link_in_bio": false,
    "instagram_link": null,
    "is_business": false,
    "is_creator": true,
    "links_in_bio": [
      "https://teamninja.com"
    ],
    "location": "Knoxville, Tennessee, United States",
    "other_links": [
      "https://twitter.com/Ninja/status/2021258921525006710/video/1"
    ],
    "speaking_language": "en",
    "tiktok_link": null,
    "twitch": {
      "description": "Just want to make people happy. Co-Founder @DrinkNutcase. ",
      "displayName": "Ninja",
      "isPartner": true,
      "language_code": [
        "en"
      ],
      "links_in_bio": [
        "https://www.youtube.com/@Ninja"
      ],
      "other_links": [],
      "panels_descriptions": [
        ""
      ],
      "panels_image": [
        ""
      ],
      "panels_titles": [
        ""
      ],
      "panels_type": [
        "DEFAULT"
      ],
      "panels_urls": [
        ""
      ],
      "profileImageURL": "https://pictures.influencersclub.workers.dev/img/9xF2wSo75avuaYCrJBHI5W6JvdSRvzHiIDnArqtx907iyo_Kh4AqzrhobcxUjG1AeS2C8kvLjB3AOwTzvkv-SuYZp6I2NrdKWbXlZoDtHbP3...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/_bbSKhfLMShIFxDJ0dA4t8F2VVSQZAPvMZ5oP9YcKXbTMCJq2lAJk5v54rAwnEPZ8y0iv3JG9te1bW6yYQyTucf2ZtegbJqQ2EBVqujjGHZ7...",
      "social_media": {
        "instagram": "ninja",
        "tiktok": "ninja",
        "youtube": "@Ninja"
      },
      "total_followers": 19217301,
      "user_id": "19571641",
      "username": "ninja"
    },
    "twitch_link": "https://twitch.tv/ninja",
    "twitter_link": null,
    "youtube_link": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | The contact email address associated with the Twitch creator. |
| `result.email_status` | The verification state of the contact email, such as 'valid'. |
| `result.twitch.total_followers` | The total follower count for the Twitch channel as an integer. |
| `result.twitch.isPartner` | A boolean indicating whether the streamer is an official Twitch Partner. |
| `result.twitch.user_id` | The unique numerical Twitch user ID represented as a string. |
| `result.twitch.social_media` | An object containing discovered connected social media usernames keyed by platform name. |
| `result.twitch.panels_urls[]` | A list of target URLs extracted from the markdown panels beneath the Twitch stream. |
| `result.age_group` | An estimated age bracket object containing 'min' and 'max' integer values. |
| `result.creator_has` | An object of boolean flags indicating presence on platforms such as Instagram, TikTok, and YouTube. |

### Notes

- The 'url' parameter must be a canonical Twitch profile URL (e.g., 'https://www.twitch.tv/ninja'); URL shorteners are not supported.
- Optional attributes like 'instagram_link', 'twitter_link', or individual panel entries may return null or empty strings when unavailable.
- If you only need cross-platform handles without demographic enrichment, use [influencers-club/twitch-connected-socials](/apis/influencers-club/twitch-connected-socials).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/twitch-creator-enrich.json`](../../../catalog/models/influencers-club/twitch-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/twitch-creator-enrich
