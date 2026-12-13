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

One Etsy listing by id or listing URL: title, description, state and availability, price in the requested currency (USD, GBP, EUR or CAD) plus the USD price, quantity, tags, materials, images, category (taxonomy node), shop identity and ships-from country.

### When to use

You have a listing id or an etsy.com/listing/{id}/ URL. Use similar_listings for discovery, listing_variations for option prices, shop_sections for the seller's sections.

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

### Notes

- Data comes from Etsy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing.json`](../../../catalog/models/etsy/listing.json) · Store page: https://www.sandbase.ai/model/etsy/listing
