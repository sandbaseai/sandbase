# BBB Profile API: pricing, parameters and code examples

`bbb/profile` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons, accreditation status and dates, file-opened/start/incorporation dates, years in…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/profile"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/profile', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/profile", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/profile", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bbb/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS www.bbb.org/{us\|ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id.  |
| `bbb_id` | string |  | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id.  |
| `country` | string |  | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone.  |
| `business_id` | string |  | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id.  |

## Details

This API retrieves a detailed Better Business Bureau (BBB) profile for a company using either its full bbb.org profile URL or a combination of its BBB office ID and business ID. It returns accreditation status, letter grade ratings, contact information, business establishment dates, and summary metrics for customer reviews and complaints.

### Use cases

- Verify a contractor's or vendor's accreditation status and BBB letter grade during onboarding.
- Extract business longevity indicators, such as years in business and incorporation dates, for risk assessment.
- Monitor total complaint volumes and average review scores across business profiles.
- Enrich merchant directories with official business addresses, leadership contacts, and category classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbb_id": "0825", "business_id": "90019908"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | HTTPS www.bbb.org/{us/ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id. |
| `bbb_id` | string | No | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id. |
| `business_id` | string | No | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id. |
| `country` | string | No | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accreditation": {
    "accredited_since": "2022-04-04",
    "is_accredited": true,
    "revoked_at": null,
    "status_code": 0,
    "texts": []
  },
  "additional_phones": null,
  "additional_websites": null,
  "address": {
    "city": "Austin",
    "formatted": "12600 Hill Country Blvd Ste R-275, Austin, TX 78738-6768",
    "line1": "12600 Hill Country Blvd Ste R-275",
    "line2": null,
    "postal_code": "78738-6768",
    "state": "TX"
  },
  "alerts": [],
  "alternate_names": [
    "SealCoat Roofing"
  ],
  "bbb_id": "0825",
  "business_description": null,
  "business_id": "90019908",
  "categories": [
    {
      "name": "Roofing Contractors",
      "url": "https://www.bbb.org/us/tx/austin/category/roofing-contractors"
    }
  ],
  "complaints_summary": {
    "closed_past_12_months": 0,
    "closed_past_3_years": 0,
    "total": 0
  },
  "complaints_url": "https://www.bbb.org/us/tx/austin/profile/roofing-contractors/fiducia-roofing-restoration-0825-90019908/complaints",
  "contacts": [
    {
      "is_management": true,
      "is_primary": null,
      "is_principal": true,
      "name": "First Name",
      "title": null
    }
  ],
  "dates": {
    "bbb_file_opened": "2006-12-21",
    "business_started": "1997-01-01",
    "business_started_locally": "1997-01-01",
    "incorporated": "2021-07-02",
    "new_owner": null
  },
  "email": null,
  "entity_type": "Limited Liability Company (LLC)",
  "has_high_risk_category": false,
  "hq_information": null,
  "id": "0825-90019908",
  "is_hq": null,
  "is_multi_location": true,
  "is_out_of_business": false,
  "latest_reviews": null,
  "latitude": 30.3,
  "license": null,
  "local_bbb": {
    "name": "BBB Heart of Texas",
    "url": "https://www.bbb.org/local-bbb/bbb-serving-the-heart-of-texas"
  },
  "longitude": -97.76,
  "name": "Fiducia Roofing & Restoration",
  "number_of_employees": null,
  "observed_at_ms": 1797262230647,
  "payment_methods": null,
  "phone": "(512) 524-7085",
  "primary_category": "Roofing Contractors",
  "primary_category_id": "10126-000",
  "products_and_services": null,
  "profile_url": "https://www.bbb.org/us/tx/austin/profile/roofing-contractors/fiducia-roofing-restoration-0825-90019908",
  "rating": {
    "grade": "A+",
    "not_rated_reason": null,
    "reasons": [
      "Customer Reviews are not used in the calculation of the BBB Letter Grade Rating."
    ]
  },
  "reviews_summary": {
    "average_star_rating": 5,
    "suppressed": false,
    "total": 1
  },
  "reviews_url": "https://www.bbb.org/us/tx/austin/profile/roofing-contractors/fiducia-roofing-restoration-0825-90019908/customer-reviews",
  "service_area_descriptions": [],
  "service_area_postal_codes": null,
  "social_media": null,
  "source_url": "https://www.bbb.org/us/tx/austin/profile/roofing-contractors/fiducia-roofing-restoration-0825-90019908",
  "website": "https://www.fiduciarestoration.com",
  "years_in_business": 29
}
```

### Response fields

| Field | Meaning |
|---|---|
| `rating.grade` | The BBB letter grade assigned to the business, such as 'A+'. |
| `accreditation.is_accredited` | Boolean indicating whether the business is accredited by the BBB. |
| `accreditation.accredited_since` | The date when the company first received BBB accreditation, formatted as YYYY-MM-DD. |
| `dates.business_started` | The date the business began operations, formatted as YYYY-MM-DD. |
| `years_in_business` | Total number of years the company has been operating. |
| `address.formatted` | Full postal address string including street, suite, city, state, and ZIP code. |
| `contacts[].name` | Full name of an identified officer, manager, or principal contact. |
| `complaints_summary.total` | Total count of closed complaints recorded against the business. |
| `reviews_summary.average_star_rating` | Average customer review rating on a scale from 1 to 5. |
| `categories[].name` | Industry or trade category name associated with the business profile. |

### Notes

- Requests require either a complete profile 'url' or both 'bbb_id' and 'business_id', which can be obtained via [bbb/search](/apis/bbb/search).
- Section-specific suffixes on the profile URL, such as '/complaints' or '/customer-reviews', are automatically handled.
- This endpoint returns summary counts for feedback; detailed complaint and review texts can be retrieved using [bbb/complaints](/apis/bbb/complaints) and [bbb/reviews](/apis/bbb/reviews).
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/profile.json`](../../../catalog/models/bbb/profile.json) · Store page: https://www.sandbase.ai/model/bbb/profile
