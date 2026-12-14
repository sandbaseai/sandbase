# Influencers.club Pinterest Creator Enrich API: pricing, parameters and code examples

`influencers-club/pinterest-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/pinterest-creator-enrich", "url": "https://www.pinterest.com/marthastewart/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/pinterest-creator-enrich', {'url': 'https://www.pinterest.com/marthastewart/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/pinterest-creator-enrich", {
  "url": "https://www.pinterest.com/marthastewart/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/pinterest-creator-enrich", sandbase.Params{
	"url": "https://www.pinterest.com/marthastewart/",
})
```

Same call via the path form: `POST /v1/api/influencers-club/pinterest-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Pinterest profile URL, such as https://www.pinterest.com/marthastewart/. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

The Influencers.club Pinterest Creator Enrich API retrieves public profile details, account metrics, and associated contact information for a specified Pinterest user. It requires a canonical Pinterest profile URL as input and can optionally enforce contact email filtering. The response delivers account-level metadata such as follower counts, board totals, pin activity, and linked external social profiles.

### Use cases

- Verify merchant verification status and linked external websites for creator partnership evaluations.
- Extract audience reach metrics, including total follower counts and board numbers, for influencer benchmarking.
- Discover cross-platform presence by parsing connected Instagram handles from Pinterest bios.
- Retrieve high-resolution profile imagery and cover assets for display within campaign management dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/pinterest-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/marthastewart/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Pinterest profile URL, such as https://www.pinterest.com/marthastewart/. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "email": null,
    "email_status": "no_email",
    "email_type": null,
    "pinterest": {
      "pk": "32088353503445352",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/dmDMPXYYixTM2R77-UD1djlzp9WQqaUVWYsqjvVhWfcjCsl_8yY10DqcR1LDYB5kCWw3cfAGIbXB-8ME6ZD5HQ3gx6K3TIcWCRMYhyON2cG7...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/3xuEHGFnfdXfKAnQtosEBSV3uQIOrRoMWevP0g8LHXmOgPGpPV3PTVqYUBxDSqu1B6LfeWCmhUVI2ynhbfx1SmROhIQE6YcFG8YRdvv68Mab...",
      "user_info": {
        "user": {
          "about": "Daily recipes, crafts, and inspiration from Martha Stewart.",
          "ads_only_profile_site": null,
          "board_count": 174,
          "created_at": "Thu, 15 Sep 2011 07:56:17 +0000",
          "domain_url": "marthastewart.com",
          "domain_verified": true,
          "eligible_profile_tabs": [
            {
              "id": "15537587462299",
              "is_default": false,
              "name": "Created",
              "tab_type": 1,
              "type": "profiletab"
            }
          ],
          "first_name": "Martha Stewart",
          "follower_count": 1867862,
          "following_count": 321,
          "full_name": "Martha Stewart",
          "id": "32088353503445352",
          "image_medium_url": "https://i.pinimg.com/75x75_RS/c8/11/4c/c8114c783347e27daef00e5d4a6ac4f3.jpg",
          "image_xlarge_url": "https://i.pinimg.com/280x280_RS/c8/11/4c/c8114c783347e27daef00e5d4a6ac4f3.jpg",
          "impressum_url": null,
          "indexed": true,
          "instagram_data": {
            "has_invalid_instagram_auth": false,
            "url": "https://www.instagram.com/marthastewart",
            "username": "marthastewart"
          },
          "interest_following_count": null,
          "is_ads_only_profile": false,
          "is_gco_account": false,
          "is_inspirational_merchant": false,
          "is_partner": true,
          "is_primary_website_verified": true,
          "is_private_profile": false,
          "is_verified_merchant": false,
          "last_pin_save_time": "Wed, 11 Nov 2026 03:00:14 +0000",
          "node_id": "VXNlcjozMjA4ODM1MzUwMzQ0NTM1Mg==",
          "partner": {
            "enable_profile_address": false,
            "featured_links": null,
            "node_id": "UGFydG5lcjozMjA4ODM1MzUwMzQ0NTM1Mg==",
            "profile_place": null
          },
          "pin_count": 105785,
          "profile_cover": {
            "images": {
              "1200x": {
                "height": 675,
                "url": "https://i.pinimg.com/1200x/69/b4/56/69b4567d322bb07f303768d7b2bada35.jpg",
                "width": 1200
              },
              "474x": {
                "height": 266,
                "url": "https://i.pinimg.com/474x/69/b4/56/69b4567d322bb07f303768d7b2bada35.jpg",
                "width": 474
              },
              "736x": {
                "height": 414,
                "url": "https://i.pinimg.com/736x/69/b4/56/69b4567d322bb07f303768d7b2bada35.jpg",
                "width": 736
              },
              "750x": {
                "height": 414,
                "url": "https://i.pinimg.com/736x/69/b4/56/69b4567d322bb07f303768d7b2bada35.jpg",
                "width": 736
              },
              "originals": {
                "height": 1080,
                "url": "https://i.pinimg.com/originals/69/b4/56/69b4567d322bb07f303768d7b2bada35.jpg",
                "width": 1920
              }
            },
            "source": "image",
            "source_id": null,
            "type": "profilecoversource",
            "video": null
          },
          "seo_canonical_domain": "www.pinterest.com",
          "seo_description": "Martha Stewart | Daily recipes, crafts, and inspiration from Martha Stewart.",
          "seo_noindex_reason": null,
          "seo_title": "Martha Stewart (marthastewart) - Profile | Pinterest",
          "type": "user",
          "username": "marthastewart",
          "verified_identity": {
            "name": "marthastewart",
            "verified": true
          },
          "website_url": "http://marthastewart.com"
        }
      },
      "username": "marthastewart"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email_status` | Availability status of the creator's email address, such as 'no_email'. |
| `result.pinterest.pk` | Unique numerical identifier string assigned to the creator's Pinterest profile. |
| `result.pinterest.user_info.user.about` | Biography text displayed on the creator's Pinterest profile. |
| `result.pinterest.user_info.user.board_count` | Total number of public boards created or maintained by the user. |
| `result.pinterest.user_info.user.follower_count` | Total count of accounts following this Pinterest creator. |
| `result.pinterest.user_info.user.pin_count` | Total number of pins saved or created by the user. |
| `result.pinterest.user_info.user.instagram_data.url` | URL to the verified or linked Instagram profile associated with the creator. |
| `result.pinterest.user_info.user.is_verified_merchant` | Boolean indicating whether the Pinterest account is authenticated as a verified merchant. |
| `result.pinterest.user_info.user.profile_cover.images.originals.url` | Direct URL to the original, full-resolution profile cover image. |

### Notes

- The 'url' parameter requires a canonical Pinterest profile URL (e.g., 'https://www.pinterest.com/username/'); URL shorteners are not supported.
- To retrieve connected social accounts across other networks, consider pairing this with [influencers-club/creators-connected-socials](/apis/influencers-club/creators-connected-socials) or cross-referencing profiles via [influencers-club/instagram-creator-enrich](/apis/influencers-club/instagram-creator-enrich).
- Each request executes a single profile lookup with no automated follow-up pagination or recursive enrichment.
- Optional attributes like email, impressum_url, or connected social links will return as null if not set or publicly exposed.
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/pinterest-creator-enrich.json`](../../../catalog/models/influencers-club/pinterest-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/pinterest-creator-enrich
