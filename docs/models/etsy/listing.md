# Etsy Listing API: pricing, parameters and code examples

`etsy/listing` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have a listing id or an etsy.com/listing/{id}/ URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/listing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/listing', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/listing", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/listing", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/etsy/listing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | An etsy.com listing URL: https://www.etsy.com/listing/{id}/..., a regional /uk/listing/{id}/ form or a {shop}.etsy.com/listing/{id} storefront URL.  |
| `currency` | string |  | Currency the listing price is returned in (Etsy's x-detected-locale). price_usd is always returned as well.  |
| `listing_id` | number |  | Numeric Etsy listing id (the number after /listing/ in a listing URL).  |

## Details

The Etsy Listing API retrieves detailed metadata for a single item on Etsy, including its title, description, pricing, inventory count, tags, and images. Requests require either a numeric listing ID or a full Etsy listing URL, with an optional target currency. It also returns shop identity, shipping origin country, and taxonomy categorization.

### Use cases

- Extracting item descriptions, materials, and image URLs for product cataloging.
- Identifying seller shop information and dispatch country for shipping calculations.
- Auditing listing taxonomy nodes and tags for competitive marketplace analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/listing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency the listing price is returned in (Etsy's x-detected-locale). price_usd is always returned as well. |
| `listing_id` | number | No | Numeric Etsy listing id (the number after /listing/ in a listing URL). |
| `url` | string | No | An etsy.com listing URL: https://www.etsy.com/listing/{id}/..., a regional /uk/listing/{id}/ form or a {shop}.etsy.com/listing/{id} storefront URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "759c74c4caa5ce37debbee489d119cde36fd9247ebd3019cbb0898fc86420917",
      "capability": "listings/listing",
      "error": {
        "code": "missing_option",
        "message": "listings/listing requires one of listing_id or url.",
        "status": 400
      },
      "feedbackRef": "a-4rO6NDRw6",
      "feedbackToken": "v1.WyI3NTljNzRjNGNhYTVjZTM3ZGViYmVlNDg5ZDExOWNkZTM2ZmQ5MjQ3ZWJkMzAxOWNiYjA4OThmYzg2NDIwOTE3IiwiZXRzeS1jb20iLCJsaXN0aW5ncy9saXN0aW5nIiwxNzk3MTUwNTQ2XQ.dqPwOGs...",
      "provider": "etsy-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of execution results and diagnostic records for the request. |
| `alexandria[].alexandriaId` | A unique identifier string assigned to this specific execution run. |
| `alexandria[].capability` | The internal capability or endpoint invoked, such as listings/listing. |
| `alexandria[].error.code` | A short machine-readable error identifier indicating failure cause. |
| `alexandria[].error.message` | A human-readable explanation of the validation failure or missing parameter. |
| `alexandria[].error.status` | The HTTP status code associated with the operation error, such as 400. |
| `alexandria[].feedbackRef` | A short reference code for tracking and troubleshooting the request. |
| `alexandria[].feedbackToken` | An encoded verification token used to submit execution feedback. |
| `alexandria[].provider` | The target platform identifier for the data request, such as etsy-com. |

### Notes

- Requests must include at least one of listing_id or url; omitting both results in a missing_option error.
- To retrieve SKU-level pricing and option choices, call [etsy/listing-variations](/apis/etsy/listing-variations).
- To discover related items based on a listing, use [etsy/similar-listings](/apis/etsy/similar-listings).
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing.json`](../../../catalog/models/etsy/listing.json) · Store page: https://www.sandbase.ai/model/etsy/listing
