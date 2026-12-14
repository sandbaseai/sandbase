# Etsy Listing Variations API: pricing, parameters and code examples

`etsy/listing-variations` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

A listing shows has_variation_pricing or you need the option values a buyer can pick.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/listing-variations", "listing_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/listing-variations', {'listing_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/listing-variations", {
  "listing_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/listing-variations", sandbase.Params{
	"listing_id": 10,
})
```

Same call via the path form: `POST /v1/api/etsy/listing-variations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency` | string |  | Currency.  |
| `listing_id` | number | yes | Listing id.  |

## Details

Variation properties of a listing (for example size or finish) with each value's availability and its price and price difference in the requested currency. Values carry undiscounted list prices; during a sale apply the listing's discount. has_variation_pricing is derived from the prices themselves, and prices_exact is false when Etsy marks the listing variation-priced but posts the same base price for every option. An empty properties list means the listing has no variations.

### When to use

A listing shows has_variation_pricing or you need the option values a buyer can pick. Needs a listing id from listing or similar_listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/listing-variations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency. |
| `listing_id` | number | Yes | Listing id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "currency": "USD",
  "has_variation_pricing": true,
  "listing_id": 1582028184,
  "observed_at_ms": 1789767410794,
  "prices_exact": true,
  "properties": [
    {
      "name": "Lid type finish",
      "property_id": 513,
      "type": "ListingMetadata_Variation_Custom1",
      "values": [
        {
          "image_id": null,
          "is_available": true,
          "listing_variation_id": 3986098762,
          "price": {
            "amount": "27.00",
            "amount_minor": 2700,
            "currency": "USD",
            "formatted": "$27.00"
          },
          "price_diff": {
            "amount": "4.00",
            "amount_minor": 400,
            "currency": "USD",
            "formatted": "$4.00"
          },
          "value": "W/rhinestones",
          "value_id": 117815404815
        }
      ]
    }
  ],
  "property_count": 1,
  "url": "https://www.etsy.com/listing/1582028184/"
}
```

### Notes

- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing-variations.json`](../../../catalog/models/etsy/listing-variations.json) · Store page: https://www.sandbase.ai/model/etsy/listing-variations
