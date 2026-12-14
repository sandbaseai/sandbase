# Influencers.club Linkedin Creator Enrich API: pricing, parameters and code examples

`influencers-club/linkedin-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/linkedin-creator-enrich", "url": "https://www.linkedin.com/in/williamhgates/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/linkedin-creator-enrich', {'url': 'https://www.linkedin.com/in/williamhgates/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/linkedin-creator-enrich", {
  "url": "https://www.linkedin.com/in/williamhgates/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/linkedin-creator-enrich", sandbase.Params{
	"url": "https://www.linkedin.com/in/williamhgates/",
})
```

Same call via the path form: `POST /v1/api/influencers-club/linkedin-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical LinkedIn profile URL, such as https://www.linkedin.com/in/williamhgates/. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

The Influencers.club Linkedin Creator Enrich API retrieves identity, contact, and professional audience metrics for a specific LinkedIn profile. It accepts a canonical LinkedIn profile URL along with an optional flag to mandate contact email availability. The response provides creator demographics, verified contact details, biography text, and platform follower counts.

### Use cases

- Verify professional contact emails and business email statuses for prospective B2B influencers.
- Ingest creator biographical details and follower metrics into a talent management database.
- Identify cross-platform presence by checking creator flags for associated Twitter and YouTube accounts.
- Segment prospective partners by estimated age brackets, geographic location, and primary speaking language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/linkedin-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.linkedin.com/in/williamhgates/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical LinkedIn profile URL, such as https://www.linkedin.com/in/williamhgates/. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "age_group": {
      "max": 75,
      "min": 67
    },
    "creator_has": {
      "linkedin": true,
      "twitter": true,
      "youtube": true
    },
    "email": "bill.gates@gatesfoundation.org",
    "email_status": "valid",
    "email_type": "business_email",
    "first_name": "Bill",
    "gender": "male",
    "has_brand_deals": true,
    "has_link_in_bio": false,
    "is_business": false,
    "is_creator": true,
    "linkedin": {
      "biography": "Chair of the Gates Foundation. Founder of Breakthrough Energy. Co-founder of Microsoft. Voracious reader. Avid traveler. Active blogger.",
      "connections": 8,
      "first_name": "Bill",
      "follower_count": 38823093,
      "full_name": "Bill Gates",
      "hashtags": [],
      "is_verified": false,
      "profile_picture_hd": "https://media.licdn.com/dms/image/v2/D5603AQF-RYZP55jmXA/profile-displayphoto-shrink_800_800/B56ZRi8g.aGsAc-/0/1736826818808?e=1798675200&v=beta&t=Nuo9I-z0Lw...",
      "user_id": "251749025",
      "username": "williamhgates"
    },
    "linkedin_link": "https://www.linkedin.com/in/williamhgates",
    "links_in_bio": [
      "https://gatesnot.es/sourcecode-li"
    ],
    "location": "Seattle, Washington, United States",
    "other_links": [
      "https://www.linkedin.com/company/gavi/"
    ],
    "speaking_language": "en",
    "twitter_link": null,
    "youtube_link": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | The resolved primary email address associated with the LinkedIn profile. |
| `result.email_status` | The deliverability and verification status of the email address, such as 'valid'. |
| `result.email_type` | The classification of the returned email address, such as 'business_email'. |
| `result.age_group.min` | The lower bound of the creator's estimated age bracket in years. |
| `result.age_group.max` | The upper bound of the creator's estimated age bracket in years. |
| `result.creator_has.twitter` | Boolean indicator showing whether the creator is known to have a connected Twitter account. |
| `result.linkedin.follower_count` | The total number of followers on the creator's LinkedIn profile. |
| `result.linkedin.biography` | The profile bio or summary text displayed on the creator's LinkedIn page. |
| `result.links_in_bio[]` | URLs extracted from the creator's profile bio or external link section. |
| `result.location` | The primary geographic location of the creator formatted as city, state, and country. |

### Notes

- The 'url' parameter requires a canonical LinkedIn profile URL (e.g., 'https://www.linkedin.com/in/username/'); shortened links are not supported.
- Optional attributes like 'twitter_link' or 'youtube_link' can return null if the creator profile does not link external accounts.
- To retrieve cross-platform profiles discovered in 'creator_has', query [influencers-club/creators-connected-socials](/apis/influencers-club/creators-connected-socials) or platform-specific endpoints like [influencers-club/x-creator-enrich](/apis/influencers-club/x-creator-enrich).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/linkedin-creator-enrich.json`](../../../catalog/models/influencers-club/linkedin-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/linkedin-creator-enrich
