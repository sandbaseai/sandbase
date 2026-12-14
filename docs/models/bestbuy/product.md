# Best Buy Product API: pricing, parameters and code examples

`bestbuy/product` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get public Bestbuy product details, displayed price, images, variants and review totals.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/product", "sku": "6507524"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/product', {'sku': '6507524'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/product", {
  "sku": "6507524"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/product", sandbase.Params{
	"sku": "6507524",
})
```

Same call via the path form: `POST /v1/api/bestbuy/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string | yes | Pattern: ^[0-9]{6,8}$.  |

## Details

This API retrieves public Best Buy product catalog data, including item names, model numbers, images, current pricing, carrier contracts, and review aggregates. Requests require a single numeric Best Buy SKU identifier passed as a string.

### Use cases

- Populating an e-commerce catalog with official product titles, model numbers, and high-resolution photo URLs.
- Comparing upfront customer costs and carrier contract offers across mobile devices.
- Displaying overall customer rating scores and total review counts on comparison pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "6507524"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sku` | string | Yes | Pattern: ^[0-9]{6,8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "brand": "Apple",
  "bsin": "JJGCQG2GTF",
  "condition": "new",
  "country": "US",
  "model_number": "MD0W4LL/A",
  "observed_at_ms": 1797150526593,
  "photos": [
    {
      "alt": "Front. Apple - iPhone 16e 128GB - Apple Intelligence (Unlocked) - White.",
      "rel": "Front_Zoom",
      "url": "https://pisces.bbystatic.com/image2/BestBuy_US/images/products/20da9f11-6aaa-4740-9f6c-32c8c6c4b5f8.jpg"
    }
  ],
  "price": {
    "currency": "USD",
    "current": 539.99,
    "mobile_contracts": [
      {
        "carrierCode": "VEZ",
        "customerPrice": 439.99,
        "isDefaultContract": true,
        "numberOfPayments": 1,
        "purchaseType": "FULL_SRP",
        "regularPrice": 599.99
      }
    ],
    "regular": 599.99,
    "restricted_message": null,
    "savings": 60,
    "savings_percent": 10
  },
  "review_summary": {
    "rating": 4.7,
    "review_count": 554,
    "syndicated": []
  },
  "seller": {
    "classification": "1P",
    "id": "bby"
  },
  "sku": "6507524",
  "title": "Apple - iPhone 16e 128GB - Apple Intelligence (Unlocked) - White",
  "url": "https://www.bestbuy.com/product/apple-iphone-16e-128gb-apple-intelligence-unlocked-white/JJGCQG2GTF",
  "variations": {
    "dimensions": [],
    "variants": []
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `sku` | The unique 6 to 8 digit Best Buy product identifier. |
| `title` | The full product title as displayed on the storefront. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the product data was captured. |
| `photos[].url` | Direct URL to a hosted product image asset. |
| `price.mobile_contracts[].carrierCode` | Identifier code for the cellular carrier associated with a hardware contract option. |
| `review_summary.rating` | The average customer review score on a 5-point scale. |
| `seller.classification` | Fulfillment classification indicating whether the item is sold directly by Best Buy (1P) or a marketplace seller. |

### Notes

- The SKU must be formatted as a numeric string between 6 and 8 digits matching the regex pattern ^[0-9]{6,8}$.
- Timestamps are provided as Unix epoch times in milliseconds.
- To access individual written customer feedback and ratings, refer to [bestbuy/reviews](/apis/bestbuy/reviews).
- To inspect local pickup and fulfillment stock for a product, use [bestbuy/availability](/apis/bestbuy/availability).
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/product.json`](../../../catalog/models/bestbuy/product.json) · Store page: https://www.sandbase.ai/model/bestbuy/product
