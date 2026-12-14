# Etsy Similar Listings API: pricing, parameters and code examples

`etsy/similar-listings` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Fan out from one known listing to related listings.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/similar-listings", "listing_id": 1442569696}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/similar-listings', {'listing_id': 1442569696})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/similar-listings", {
  "listing_id": 1442569696
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/similar-listings", sandbase.Params{
	"listing_id": 1442569696,
})
```

Same call via the path form: `POST /v1/api/etsy/similar-listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum number of listings to return.  |
| `currency` | string |  | Currency.  |
| `listing_id` | number | yes | Seed listing id.  |

## Details

Returns a list of Etsy listing recommendations related to a specific seed listing. It requires a seed `listing_id` and accepts optional parameters for `currency` and a `limit` on the number of returned items. Each result includes basic product metadata, pricing, shop info, and primary image links.

### Use cases

- Discover related products starting from an initial known listing identifier.
- Monitor competitive pricing and offerings within the same product subcategory.
- Identify competing Etsy shops that produce similar or substitute goods.
- Build product recommendation feeds or related-item carousels in external shopping apps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/similar-listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 1442569696}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency. |
| `limit` | number | No | Maximum number of listings to return. |
| `listing_id` | number | Yes | Seed listing id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "currency": "USD",
  "listings": [
    {
      "category_path": "home_and_living.kitchen_and_dining.drink_and_barware.drinkware",
      "discount_percent": null,
      "favorites": 0,
      "has_variation_pricing": false,
      "image_url": "https://i.etsystatic.com/38814377/r/il/4d7354/4846729565/il_fullxfull.4846729565_4mbl.jpg",
      "is_available": true,
      "is_bestseller": false,
      "is_digital": false,
      "is_on_vacation": false,
      "is_sold_out": false,
      "listing_id": 1442564560,
      "price": {
        "amount": "15.00",
        "amount_minor": 1500,
        "currency": "USD",
        "formatted": "$15.00"
      },
      "price_usd_minor": 1500,
      "sale_price": null,
      "sale_price_usd_minor": null,
      "shop": {
        "shop_id": 38814377,
        "shop_name": "AMGDesignsNC"
      },
      "state": "active",
      "title": "Coffee Glass, Iced Coffee Glass, Beer Can Glass, Coffee Coffee Coffee, Coffee Glass Can",
      "url": "https://www.etsy.com/listing/1442564560/coffee-glass-iced-coffee-glass-beer-can"
    }
  ],
  "observed_at_ms": 1797239613074,
  "seed_listing_id": 1442569696
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of recommended listings returned in the response. |
| `seed_listing_id` | The numeric ID of the listing used to generate the recommendations. |
| `listings[].listing_id` | The unique numeric identifier for the recommended listing. |
| `listings[].title` | The product title string for the recommended listing. |
| `listings[].category_path` | Dot-delimited taxonomy hierarchy representing the listing's category classification. |
| `listings[].price.amount` | The listing price formatted as a decimal string. |
| `listings[].price.amount_minor` | The listing price represented in minor currency units (cents). |
| `listings[].shop.shop_id` | The unique numeric identifier for the shop selling the listing. |
| `listings[].is_available` | A boolean indicating whether the recommended listing is currently available for purchase. |
| `listings[].image_url` | The direct URL to the primary product image for the listing. |

### Notes

- Pagination is not supported; offset parameters are ignored and only the first batch up to `limit` is returned.
- Results are recommendation-driven and may change dynamically across different requests for the same seed listing.
- Full product details or variation breakdowns can be fetched via [etsy/listing](/apis/etsy/listing) and [etsy/listing-variations](/apis/etsy/listing-variations).
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/similar-listings.json`](../../../catalog/models/etsy/similar-listings.json) · Store page: https://www.sandbase.ai/model/etsy/similar-listings
