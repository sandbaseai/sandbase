# StockX Get Product API: pricing, parameters and code examples

`stockx/get-product` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Price and market check for one known product.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/get-product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/get-product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/get-product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/get-product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/stockx/get-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$.  |
| `url` | string |  | Product page URL (https://stockx.com/{urlKey}), alternative to id.  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |

## Details

Returns comprehensive catalog details and live market metrics for a single StockX product. The endpoint accepts a StockX product URL, product URL slug, or product UUID, alongside an optional country code. It provides product metadata, overall market pricing, and size-specific market breakdowns.

### Use cases

- Look up catalog details such as style code, colorway, and retail price for a specific product.
- Monitor real-time lowest asks, highest bids, and recent sale prices across all available sizes.
- Analyze annual and 90-day transaction volumes, historical price ranges, and market volatility.
- Retrieve individual variant UUIDs required to query size-level order books and trade histories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/get-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://stockx.com/air-jordan-11-retro-space-jam-2026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `id` | string | No | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$. |
| `url` | string | No | Product page URL (https://stockx.com/{urlKey}), alternative to id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "colorway": "Black/Varsity Royal-White",
  "condition": "New & Verified",
  "content_group": "sneakers",
  "country": "US",
  "currency": "USD",
  "id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e",
  "image_url": "https://images.stockx.com/images/Air-Jordan-11-Retro-Space-Jam-2026.jpg?fit=fill&bg=FFFFFF&w=700&h=500&fm=webp&auto=compress&q=90&dpr=2&trim=color&updated_at...",
  "listing_type": "STANDARD",
  "lock_buying": false,
  "lock_selling": false,
  "market": {
    "annual": {
      "average_price": 290,
      "high": 999,
      "low": 150,
      "sales_count": 11104
    },
    "ask_levels": [
      {
        "count": 2268,
        "expected_delivery": null,
        "inventory_type": null,
        "latest_delivery": null,
        "level": "standard",
        "lowest_ask": 253,
        "lowest_ask_with_fee": 268.18
      }
    ],
    "highest_bid": 306,
    "last_90_days": {
      "average_price": 291,
      "range_high": 0,
      "range_low": 0,
      "sales_count": 11107
    },
    "last_sale": 288,
    "last_sale_change_percentage": 0.13834,
    "last_sale_change_value": 35,
    "lowest_ask": 253,
    "number_of_asks": 2268,
    "number_of_bids": 506,
    "price_premium": 0.226,
    "sales_last_72_hours": 8752,
    "volatility": 0.064213
  },
  "minimum_bid": 1,
  "observed_at_ms": 1797239575165,
  "primary_title": "Jordan 11 Retro",
  "product_category": "sneakers",
  "release_date": "2026-12-12",
  "retail_price": 235,
  "size_descriptor": "Size",
  "style_id": "CT8012-900",
  "title": "Jordan 11 Retro Space Jam (2026)",
  "traits": [
    {
      "format": null,
      "name": "Style",
      "value": "CT8012-900"
    }
  ],
  "url": "https://stockx.com/air-jordan-11-retro-space-jam-2026",
  "url_key": "air-jordan-11-retro-space-jam-2026",
  "variants": [
    {
      "ask_levels": [
        {
          "count": 0,
          "expected_delivery": null,
          "inventory_type": null,
          "latest_delivery": null,
          "level": "standard",
          "lowest_ask": null,
          "lowest_ask_with_fee": null
        }
      ],
      "highest_bid": 260,
      "id": "01a2033d-055d-75fa-8438-f60341148145",
      "last_90_days_average_price": 330,
      "last_90_days_sales_count": 1,
      "last_sale": 280,
      "lowest_ask": null,
      "number_of_asks": 0,
      "number_of_bids": 4,
      "sales_last_72_hours": 1,
      "size": "3.5"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique product UUID assigned by StockX. |
| `style_id` | Manufacturer style code or SKU for the product. |
| `retail_price` | Original manufacturer retail price in the currency indicated by the currency field. |
| `market.lowest_ask` | Current lowest ask price across all sizes, excluding buyer processing fees. |
| `market.highest_bid` | Current highest active bid price across all sizes. |
| `market.ask_levels[].lowest_ask_with_fee` | Lowest asking price including platform buyer fees for a specific fulfillment tier, such as standard or express. |
| `market.annual.sales_count` | Total number of completed sales recorded over the trailing 365 days. |
| `variants[].id` | Unique UUID for a specific size variant, used as an input for variant-level endpoints. |
| `variants[].size` | Shoe or apparel size label for the variant. |
| `variants[].lowest_ask` | Lowest available ask price for this specific size variant, or null if no active asks exist. |

### Notes

- You can identify the item using either id (URL slug or UUID) or url (the full product URL).
- Supported country parameter values include US (prices in USD) and GB (prices in GBP).
- Use [stockx/search-products](/apis/stockx/search-products) or [stockx/browse-products](/apis/stockx/browse-products) to discover product slugs, and use the returned variants[].id values with [stockx/get-sales](/apis/stockx/get-sales) or [stockx/get-price-levels](/apis/stockx/get-price-levels).
- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-product.json`](../../../catalog/models/stockx/get-product.json) · Store page: https://www.sandbase.ai/model/stockx/get-product
