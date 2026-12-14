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

One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons, accreditation status and dates, file-opened/start/incorporation dates, years in business, entity type, categories, address, coordinates, contacts, websites, social links, local BBB office, alerts, and complaint and customer-review totals.

### When to use

One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons, accreditation status and dates, file-opened/start/incorporation dates, years in business, entity type, categories, address, coordinates, contacts, websites, social links, local BBB office, alerts, and complaint and customer-review totals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "<id>",
  "bbb_id": "<bbb_id>",
  "business_id": "<business_id>",
  "name": "<name>",
  "alternate_names": [],
  "profile_url": "<profile_url>",
  "complaints_url": "<complaints_url>",
  "reviews_url": "<reviews_url>",
  "website": "<website>",
  "additional_websites": [],
  "phone": "<phone>",
  "additional_phones": [],
  "email": "<email>",
  "rating": {},
  "accreditation": {},
  "dates": {},
  "years_in_business": 0,
  "entity_type": "<entity_type>",
  "number_of_employees": 0,
  "is_out_of_business": false,
  "is_hq": false,
  "is_multi_location": false,
  "hq_information": {},
  "business_description": "<business_description>",
  "products_and_services": "<products_and_services>",
  "primary_category": "<primary_category>",
  "primary_category_id": "<primary_category_id>",
  "categories": [],
  "has_high_risk_category": false,
  "address": {},
  "latitude": 0,
  "longitude": 0,
  "service_area_descriptions": [],
  "service_area_postal_codes": [],
  "contacts": [],
  "social_media": [],
  "local_bbb": {},
  "reviews_summary": {},
  "complaints_summary": {},
  "alerts": [],
  "latest_reviews": [],
  "payment_methods": [],
  "license": {},
  "source_url": "<source_url>",
  "observed_at_ms": 0
}
```

### Notes

- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/profile.json`](../../../catalog/models/bbb/profile.json) · Store page: https://www.sandbase.ai/model/bbb/profile
