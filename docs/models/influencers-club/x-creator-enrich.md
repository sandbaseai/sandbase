# Influencers.club X Creator Enrich API: pricing, parameters and code examples

`influencers-club/x-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/x-creator-enrich", "url": "https://www.twitter.com/nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/x-creator-enrich', {'url': 'https://www.twitter.com/nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/x-creator-enrich", {
  "url": "https://www.twitter.com/nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/x-creator-enrich", sandbase.Params{
	"url": "https://www.twitter.com/nasa",
})
```

Same call via the path form: `POST /v1/api/influencers-club/x-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical X profile URL, such as https://x.com/mkbhd. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

The Influencers.club X Creator Enrich API retrieves profile metadata, social presence indicators, and verified contact details for a specific X (Twitter) account. It requires a canonical X profile URL and accepts an optional parameter to require contact email data. The response includes platform metrics such as follower counts, engagement figures, bio links, and cross-platform profile flags.

### Use cases

- Verify business or creator status and contact emails for outreach campaigns.
- Evaluate X engagement performance, including follower counts and average likes.
- Identify which other social platforms an X creator operates on.
- Extract external bio links and shared media links from an account profile.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/x-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.twitter.com/nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical X profile URL, such as https://x.com/mkbhd. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "creator_has": {
      "instagram": true,
      "twitch": true,
      "twitter": true,
      "youtube": true
    },
    "email": "public-inquiries@hq.nasa.gov",
    "email_status": "valid",
    "email_type": "role_based_email",
    "first_name": "@nasa",
    "gender": "",
    "has_brand_deals": true,
    "has_link_in_bio": false,
    "instagram_link": null,
    "is_business": true,
    "is_creator": false,
    "links_in_bio": [
      "https://go.nasa.gov/astro2026"
    ],
    "location": "United States",
    "other_links": [
      "https://twitter.com/NASA/status/2005741618918289657/photo/1"
    ],
    "speaking_language": "en",
    "twitch_link": null,
    "twitter": {
      "avg_likes": 9173.58,
      "biography": "Making the seemingly impossible, possible. ✨",
      "direct_messaging": false,
      "engagement_percent": 0,
      "exists": true,
      "follower_count": 92015657,
      "following_count": 115,
      "full_name": "NASA",
      "is_verified": true,
      "join_date": "2007-12-19",
      "language_code": [
        "en"
      ],
      "links_in_bio": [
        "https://www.nasa.gov/"
      ],
      "location": "Pale Blue Dot",
      "media_count": 28288,
      "most_recent_post_date": "2026-12-14",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/Xwzx2Xz1aJAQUMBvsy9fGTnYpiN5d-NWskRsAKOEIHuVAtCjsL1RGS1GE0T454EcLhEyhhC_tmPz3y3LERI_61tRE6tkz37y4EUWKzr291LD...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/QJCw34AekCm-y3ccLXFWh8nSz1CKAxCJqCP01rvL8rhJSMiau68xtGGgRT-0pVm7YVZD-MmgBE2ht6-W1o2L-U_ylhdCxUDTzImQzokvsJXm...",
      "streamer": false,
      "subscriber_button": false,
      "super_followed_by": false,
      "userid": "11348282",
      "username": "nasa",
      "uses_link_in_bio": false
    },
    "twitter_link": "https://www.twitter.com/nasa",
    "youtube_link": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | The primary contact email address associated with the account profile. |
| `result.email_status` | The deliverability or validation status of the returned email address, such as 'valid'. |
| `result.creator_has.instagram` | Boolean flag indicating whether the creator has an associated Instagram account. |
| `result.is_business` | Boolean flag indicating whether the profile is classified as a business account. |
| `result.links_in_bio[]` | List of external destination URLs discovered in the user's profile biography. |
| `result.twitter.follower_count` | The total number of accounts following this profile on X. |
| `result.twitter.avg_likes` | The average number of likes per post calculated for this account. |
| `result.twitter.is_verified` | Boolean flag indicating whether the X account holds verified status. |
| `result.twitter.join_date` | The date the account was created on the platform, formatted as YYYY-MM-DD. |
| `result.twitter.most_recent_post_date` | The date of the creator's latest published post, formatted as YYYY-MM-DD. |

### Notes

- Requests must use a full canonical profile URL (such as https://x.com/username or https://www.twitter.com/username); URL shorteners are not supported.
- Optional fields such as cross-platform links (e.g., youtube_link, instagram_link) return null when no linked account is discovered.
- To map out linked social profiles across other networks from an X handle, see [influencers-club/x-connected-socials](/apis/influencers-club/x-connected-socials).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/x-creator-enrich.json`](../../../catalog/models/influencers-club/x-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/x-creator-enrich
