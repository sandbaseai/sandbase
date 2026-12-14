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
  -d '{"model": "etsy/listing-variations", "listing_id": 1442569696}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/listing-variations', {'listing_id': 1442569696})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/listing-variations", {
  "listing_id": 1442569696
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/listing-variations", sandbase.Params{
	"listing_id": 1442569696,
})
```

Same call via the path form: `POST /v1/api/etsy/listing-variations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency` | string |  | Currency.  |
| `listing_id` | number | yes | Listing id.  |

## Details

This API returns the selectable variation options, availability, and tier-specific pricing for an Etsy listing in the requested currency. It requires a numeric Etsy listing ID and accepts an optional currency code. If the specified listing does not configure multiple options, the API returns an empty property list.

### Use cases

- Retrieve all selectable product options such as size, color, or material for an item.
- Compare price differences between different tiers or finishes of a single listing.
- Verify whether an item uses flat pricing or varies by selected attribute.
- Sync real-time variation availability and attribute types into an inventory catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/listing-variations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 1442569696}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency. |
| `listing_id` | number | Yes | Listing id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "currency": "USD",
  "has_variation_pricing": false,
  "listing_id": 1442569696,
  "observed_at_ms": 1797239609333,
  "prices_exact": true,
  "properties": [],
  "property_count": 0,
  "url": "https://www.etsy.com/listing/1442569696/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `currency` | The three-letter currency code used for the variation prices. |
| `has_variation_pricing` | Indicates whether the price varies across different option selections. |
| `listing_id` | The unique numeric identifier of the Etsy listing. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the listing data was checked. |
| `prices_exact` | False if Etsy flagged variation pricing but output uniform base prices across options; otherwise true. |
| `properties` | List of variation attribute groups and their respective option values. |
| `property_count` | The total number of variation property groups configured on the listing. |
| `url` | The canonical web URL of the Etsy listing. |

### Notes

- Input listing identifiers can be retrieved using [etsy/listing](/apis/etsy/listing) or [etsy/similar-listings](/apis/etsy/similar-listings).
- An empty properties list and a property_count of 0 indicate the listing has no selectable buyer options.
- Variation prices reflect undiscounted list prices; listing-level sale discounts must be applied manually.
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing-variations.json`](../../../catalog/models/etsy/listing-variations.json) · Store page: https://www.sandbase.ai/model/etsy/listing-variations
