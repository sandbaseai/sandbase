# StockX Search Products API: pricing, parameters and code examples

`stockx/search-products` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find products and their url_key by keyword.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/search-products", "query": "jordan 1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/search-products', {'query': 'jordan 1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/search-products", {
  "query": "jordan 1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/search-products", sandbase.Params{
	"query": "jordan 1",
})
```

Same call via the path form: `POST /v1/api/stockx/search-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page index.  |
| `sort` | string |  | Sort id as the site names it (getBrowseSorts).  |
| `limit` | number |  | Results per page (the web app uses 10, 20 or 40).  |
| `query` | string | yes | Search text.  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |

## Details

Search StockX products by text (sneakers, apparel, collectibles, ...) for one market; returns product cards with ask counts per service level and per-category result counts.

### When to use

Find products and their url_key by keyword. Then call get_product for market data per size, get_sales for recent sales or get_price_levels for the order book. The site caps a query at 1000 results; use browse_products with filters to go deeper.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/search-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "jordan 1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `limit` | number | No | Results per page (the web app uses 10, 20 or 40). |
| `page` | number | No | 1-based page index. |
| `query` | string | Yes | Search text. |
| `sort` | string | No | Sort id as the site names it (getBrowseSorts). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "count": 77666,
      "id": "sneakers",
      "name": null
    }
  ],
  "country": "US",
  "currency": "USD",
  "limit": 5,
  "next_page": 2,
  "observed_at_ms": 1791622309081,
  "page": 1,
  "page_count": 200,
  "products": [
    {
      "ask_levels": [
        {
          "count": 495,
          "expected_delivery": null,
          "inventory_type": "CUSTODIAL",
          "latest_delivery": null,
          "level": "expressStandard",
          "lowest_ask": 251,
          "lowest_ask_with_fee": 272.39
        }
      ],
      "brand": "Jordan",
      "categories": null,
      "description": null,
      "gender": null,
      "highest_bid": null,
      "highest_bid_updated_at": null,
      "id": "019cfdb4-3545-7b24-8773-11f7411145fb",
      "image_url": "https://images.stockx.com/images/Air-Jordan-1-Retro-Low-OG-SP-Travis-Scott-Sail-Tropical-Pink-Product.jpg?fit=fill&bg=FFFFFF&w=140&h=100&fm=webp&auto=compres...",
      "listing_type": "STANDARD",
      "lowest_ask": null,
      "lowest_ask_updated_at": null,
      "model": null,
      "primary_title": "Jordan 1 Retro Low OG SP",
      "product_category": "sneakers",
      "release_date": null,
      "secondary_title": "Travis Scott Sail Tropical Pink",
      "title": "Jordan 1 Retro Low OG SP Travis Scott Sail Tropical Pink",
      "url": "https://stockx.com/air-jordan-1-retro-low-og-sp-travis-scott-sail-tropical-pink",
      "url_key": "air-jordan-1-retro-low-og-sp-travis-scott-sail-tropical-pink",
      "variant_count": null,
      "variant_id": null,
      "variant_size": null
    }
  ],
  "query": "jordan 1",
  "result_count": 5,
  "sort": "featured",
  "total": 1000
}
```

### Notes

- Data comes from StockX through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/search-products.json`](../../../catalog/models/stockx/search-products.json) · Store page: https://www.sandbase.ai/model/stockx/search-products
