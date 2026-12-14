# Alibaba B2b Price Tiers API: pricing, parameters and code examples

`alibaba/b2b-price-tiers` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product posts a ladder, otherwise one record per SKU (colour or other variant, labeled in variant and sku_id) at the…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-price-tiers", "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-price-tiers', {'url': 'https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/b2b-price-tiers", {
  "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/b2b-price-tiers", sandbase.Params{
	"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html",
})
```

Same call via the path form: `POST /v1/api/alibaba/b2b-price-tiers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$.  |

## Details

This API retrieves advertised B2B unit pricing ladders and minimum order quantity (MOQ) prices in USD for Alibaba products. It takes a canonical Alibaba product detail URL as input. When quantity discount ladders are available, it returns pricing per order volume tier; otherwise, it returns prices per SKU variant.

### Use cases

- Calculate estimated product purchasing costs across different order quantity thresholds.
- Track wholesale pricing adjustments and volume discounts over time for specific listings.
- Compare unit price discount curves between competing suppliers on Alibaba.
- Evaluate supplier minimum order quantities (MOQ) against expected procurement budgets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-price-tiers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "observed_at_ms": 1797150518413,
  "records": [
    {
      "currency": "USD",
      "display_price": "$0.38",
      "id": "1601651021684",
      "maximum_quantity": 4999,
      "minimum_quantity": 100,
      "unit": "piece",
      "unit_price": 0.38
    }
  ],
  "source_url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `complete` | Indicates whether all price records for the listing have been fully loaded. |
| `observed_at_ms` | Unix timestamp in milliseconds marking when the pricing data was captured. |
| `records[]` | List of price tier or SKU variant pricing objects for the listing. |
| `records[].currency` | Three-letter ISO currency code for the price, such as USD. |
| `records[].display_price` | Formatted price string including the currency symbol as displayed on the source listing. |
| `records[].id` | Unique numeric product identifier extracted from the URL. |
| `records[].maximum_quantity` | Upper bound of units in the tier required to qualify for this unit price. |
| `records[].minimum_quantity` | Lower bound of units required to qualify for this unit price. |
| `records[].unit` | Sales unit of measure for the item, such as piece. |
| `records[].unit_price` | Numeric unit price in USD excluding shipping, taxes, and customization fees. |

### Notes

- The url parameter must match the exact Alibaba product detail format: https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html without query strings or fragments.
- Returned prices cover product baseline pricing only and do not include shipping costs, local taxes, or custom branding additions.
- To extract complete catalog metadata, descriptions, or supplier details for a product, use [alibaba/b2b-product](/apis/alibaba/b2b-product) alongside this endpoint.
- Data comes from Alibaba and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-price-tiers.json`](../../../catalog/models/alibaba/b2b-price-tiers.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-price-tiers
