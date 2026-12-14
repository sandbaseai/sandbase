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

One StockX product by url_key or UUID: identity, style code, colorway, retail price, release date, market state (lowest ask, highest bid, last sale, 90-day and annual statistics, volatility, price premium) and the same market state per size variant.

### When to use

Price and market check for one known product. Use search_products or browse_products to find the url_key; use the variant ids here for size-level get_sales / get_price_levels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/get-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `id` | string | No | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$. |
| `url` | string | No | Product page URL (https://stockx.com/{urlKey}), alternative to id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "colorway": "Black/White/Game Royal",
  "condition": "New & Verified",
  "content_group": "sneakers",
  "country": "US",
  "currency": "USD",
  "id": "019c8c79-5b21-75a2-adb2-591768ff9b7c",
  "image_url": "https://images.stockx.com/images/Air-Jordan-1-Retro-High-OG-Royal-2026.jpg?fit=fill&bg=FFFFFF&w=700&h=500&fm=webp&auto=compress&q=90&dpr=2&trim=color&updated...",
  "listing_type": "STANDARD",
  "lock_buying": false,
  "lock_selling": false,
  "market": {
    "annual": {
      "average_price": 162,
      "high": 331,
      "low": 27,
      "sales_count": 1427
    },
    "ask_levels": [
      {
        "count": 518,
        "expected_delivery": null,
        "inventory_type": null,
        "latest_delivery": null,
        "level": "standard",
        "lowest_ask": 147,
        "lowest_ask_with_fee": 155.82
      }
    ],
    "highest_bid": 150,
    "last_90_days": {
      "average_price": 162,
      "range_high": 0,
      "range_low": 0,
      "sales_count": 1427
    },
    "last_sale": 147,
    "last_sale_change_percentage": -0.126653,
    "last_sale_change_value": -21,
    "lowest_ask": 147,
    "number_of_asks": 518,
    "number_of_bids": 669,
    "price_premium": -0.205,
    "sales_last_72_hours": 90,
    "volatility": 0.048845
  },
  "minimum_bid": 1,
  "observed_at_ms": 1792649210582,
  "primary_title": "Jordan 1 Retro High OG",
  "product_category": "sneakers",
  "release_date": "2026-10-10",
  "retail_price": 185,
  "size_descriptor": "Size",
  "style_id": "IQ5495-005",
  "title": "Jordan 1 Retro High OG Royal (2026)",
  "traits": [
    {
      "format": null,
      "name": "Style",
      "value": "IQ5495-005"
    }
  ],
  "url": "https://stockx.com/air-jordan-1-retro-high-og-royal-2026",
  "url_key": "air-jordan-1-retro-high-og-royal-2026",
  "variants": [
    {
      "ask_levels": [
        {
          "count": 19,
          "expected_delivery": null,
          "inventory_type": null,
          "latest_delivery": null,
          "level": "standard",
          "lowest_ask": 166,
          "lowest_ask_with_fee": 175.96
        }
      ],
      "highest_bid": 131,
      "id": "019c8c7c-359d-72de-95bb-069eea417659",
      "last_90_days_average_price": 178,
      "last_90_days_sales_count": 9,
      "last_sale": 145,
      "lowest_ask": 166,
      "number_of_asks": 19,
      "number_of_bids": 19,
      "sales_last_72_hours": 0,
      "size": "7"
    }
  ]
}
```

### Notes

- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-product.json`](../../../catalog/models/stockx/get-product.json) · Store page: https://www.sandbase.ai/model/stockx/get-product
