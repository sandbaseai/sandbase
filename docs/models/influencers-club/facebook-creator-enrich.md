# Influencers.club Facebook Creator Enrich API: pricing, parameters and code examples

`influencers-club/facebook-creator-enrich` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "influencers-club/facebook-creator-enrich", "url": "https://www.facebook.com/natgeo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/facebook-creator-enrich', {'url': 'https://www.facebook.com/natgeo'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/facebook-creator-enrich", {
  "url": "https://www.facebook.com/natgeo"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/facebook-creator-enrich", sandbase.Params{
	"url": "https://www.facebook.com/natgeo",
})
```

Same call via the path form: `POST /v1/api/influencers-club/facebook-creator-enrich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Facebook profile URL, such as https://www.facebook.com/natgeo. Short links are unsupported.  |
| `email_required` | string |  | email required  |

## Details

This API retrieves metadata, public contact info, and profile assets for a specific Facebook creator or business page. It accepts a canonical Facebook profile URL alongside an optional email requirement filter. The response includes page category details, follower metrics, profile and cover image URLs, and discovered contact emails.

### Use cases

- Verify follower counts and category classification for Facebook creator pages.
- Retrieve high-resolution avatar and cover photo image assets for creator profiles.
- Extract external website links and business information for partner discovery.
- Check for available public contact email addresses associated with a Facebook page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/facebook-creator-enrich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/natgeo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Facebook profile URL, such as https://www.facebook.com/natgeo. Short links are unsupported. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "email": null,
    "email_status": "no_email",
    "email_type": null,
    "facebook": {
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/d2gDIJeVI1hp5kYWGYxg05AKrPlmNL15wsb9hNbfYBPI7RktcrCF6O8c4Y2iFrIeoSLjUIR4MIWlTST7XrOIG2dfPEp1kNeSRgKl0M5MgtUv...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/BTx0XuBERfPj4ZqJxGejTRqzsrtGmoisvgJDPlogLBJbdVqZQfwiR3C2Ayby3WMKbdKsFOczyC2BoDEUiylVaBzbjWpl5oMyuF-TYMnu5I8e...",
      "user_id": "100044623170418",
      "user_info": {
        "cover_photo": "https://scontent.fclj3-1.fna.fbcdn.net/v/t39.99422-6/913625246_2326995468150525_3923716387263666111_n.png?stp=dst-png&cstp=mx1640x720&ctp=s960x960&_nc_cat=10...",
        "gender": "NEUTER",
        "id": "100044623170418",
        "name": "National Geographic",
        "page_address": null,
        "page_business_hours": null,
        "page_business_price": null,
        "page_category": "Page · Media/news company",
        "page_email": null,
        "page_followers": "51M followers",
        "page_likes": null,
        "page_name": "National Geographic",
        "page_phone": null,
        "page_rating": null,
        "page_services": null,
        "page_social_accounts": null,
        "page_url": "https://www.facebook.com/natgeo",
        "page_website": "nationalgeographic.com",
        "profile_pic": "https://scontent.fclj3-1.fna.fbcdn.net/v/t39.30808-1/475979419_1182307929933302_8257114326919725462_n.jpg?stp=dst-jpg_tt6&cstp=mx400x400&ctp=s200x200&_nc_cat..."
      }
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.email` | Discovered public or contact email address for the creator, or null if none is found. |
| `result.email_status` | Email discovery status code, such as 'no_email'. |
| `result.facebook.user_id` | Unique numerical Facebook identifier for the user or page account. |
| `result.facebook.profile_picture_hd` | URL to the high-definition profile photo asset. |
| `result.facebook.user_info.name` | Display name of the Facebook page or creator profile. |
| `result.facebook.user_info.page_category` | Categorization text indicating the type and classification of the page. |
| `result.facebook.user_info.page_followers` | Formatted follower count string, such as '51M followers'. |
| `result.facebook.user_info.page_website` | External website URL listed in the page's public profile info. |

### Notes

- The `url` parameter requires a canonical Facebook profile URL (for example, `https://www.facebook.com/natgeo`); short links are not supported.
- Optional profile attributes like `page_phone`, `page_rating`, and `page_business_hours` return `null` when not populated on the public Facebook profile.
- To look up cross-platform social profiles for a creator, reference [influencers-club/creators-connected-socials](/apis/influencers-club/creators-connected-socials).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/facebook-creator-enrich.json`](../../../catalog/models/influencers-club/facebook-creator-enrich.json) · Store page: https://www.sandbase.ai/model/influencers-club/facebook-creator-enrich
