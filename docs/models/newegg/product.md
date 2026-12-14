# Newegg Product API: pricing, parameters and code examples

`newegg/product` · data API · Newegg · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Live price and stock for one Newegg US item number (N82E16814932771, 14-932-771, open-box variant 14-932-771R, or marketplace 9SIB0GJKJ60641): displayed price, list price, instant savings, shipping, 30-day low,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "newegg/product", "item_number": "14-932-771R"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('newegg/product', {'item_number': '14-932-771R'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("newegg/product", {
  "item_number": "14-932-771R"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "newegg/product", sandbase.Params{
	"item_number": "14-932-771R",
})
```

Same call via the path form: `POST /v1/api/newegg/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_number` | string | yes | Newegg item number as shown by search or open_box: N82E16814932771, 14-932-771, 14-932-771R (open-box unit), 9UC14-932-771 (combo) or 9SIB0GJKJ60641 (marketplace). Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{3,23})[A-Za-z0-9]$.  |

## Details

The Newegg Product API returns current pricing, stock status, seller information, and item metadata for a specific Newegg US listing. It requires a valid Newegg item number, which can represent standard retail items, open-box units, bundles, or marketplace products. Output includes detailed cost breakdowns, stock availability indicators, condition flags, and return policies.

### Use cases

- Monitor inventory availability and purchase limits for out-of-stock or open-box computer components.
- Verify product condition flags to distinguish between new, refurbished, and open-box items.
- Audit seller identity, shipping fees, and applicable return warranties for marketplace merchandise.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/newegg/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_number": "14-932-771R"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_number` | string | Yes | Newegg item number as shown by search or open_box: N82E16814932771, 14-932-771, 14-932-771R (open-box unit), 9UC14-932-771 (combo) or 9SIB0GJKJ60641 (marketplace). Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{3,23})[A-Za-z0-9]$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "brand": "GIGABYTE",
  "category": {
    "category": "VGA",
    "department": "VGA",
    "group": "Components",
    "subcategory": "GPUs / Video Graphics Cards"
  },
  "condition": {
    "is_new": false,
    "is_open_box": true,
    "is_refurbished": false,
    "label": "open_box"
  },
  "images": [
    "https://c1.neweggimages.com/productimage/nb640/14-932-771-02.jpg"
  ],
  "in_stock": false,
  "is_active": false,
  "item_number": "14-932-771R",
  "limit_quantity": 1,
  "model_number": "GV-N507TWF3OC-16GD",
  "observed_at_ms": 1797167845956,
  "price": {
    "currency": "USD",
    "current": 1399.99,
    "final_with_shipping": 1399.99,
    "free_shipping": true,
    "instant_savings": 0,
    "is_lowest_price": false,
    "list": 1399.99,
    "lowest_30_days": null,
    "map": null,
    "original": 1419.99,
    "price_range_max": null,
    "price_range_min": null,
    "shipping_charge": 0
  },
  "rating": {
    "average": 0,
    "count": 0
  },
  "requested_item_number": "14-932-771R",
  "retailer": "newegg",
  "seller": {
    "name": "Newegg",
    "rating": null,
    "review_count": null,
    "sold_by_retailer": true
  },
  "ships_from": null,
  "source_url": "https://www.newegg.com/product/api/ProductRealtime?ItemNumber=14-932-771R",
  "stock_indicator": 0,
  "stock_message": "OUT OF STOCK",
  "title": "GIGABYTE WindForce GeForce RTX 5070 Ti Graphics Card GV-N507TWF3OC-16GD",
  "url": "https://www.newegg.com/gigabyte-windforce-gv-n507twf3oc-16gd-geforce-rtx-5070-ti-16gb-graphics-card-triple-fans/p/N82E16814932771R",
  "warranty": "Final Sale Return Policy"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `item_number` | The resolved Newegg item identifier for the listing. |
| `in_stock` | Boolean flag indicating whether the item is currently available for purchase. |
| `stock_message` | Human-readable inventory status string, such as 'OUT OF STOCK'. |
| `price.shipping_charge` | The shipping cost applied to the item, formatted as a number. |
| `condition.label` | Standardized string indicating item condition, such as 'open_box'. |
| `seller.name` | Name of the merchant or entity selling the product. |
| `seller.sold_by_retailer` | Boolean indicating whether the item is sold directly by Newegg rather than a third-party seller. |
| `limit_quantity` | Maximum number of units a customer can purchase in a single order. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the product data was captured. |

### Notes

- Accepts multiple item number formats, including standard numbers (N82E16814932771 or 14-932-771), open-box variants (14-932-771R), combos (9UC14-932-771), and marketplace IDs (9SIB0GJKJ60641).
- Valid item numbers can be discovered through [newegg/search](/apis/newegg/search) or filtered for discounted hardware using [newegg/open-box](/apis/newegg/open-box).
- Data comes from Newegg and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/newegg/product.json`](../../../catalog/models/newegg/product.json) · Store page: https://www.sandbase.ai/model/newegg/product
