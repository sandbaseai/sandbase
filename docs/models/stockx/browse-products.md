# StockX Browse Products API: pricing, parameters and code examples

`stockx/browse-products` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Walk a catalogue slice by category, brand, size, price range or gender instead of free text.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/browse-products", "category": "sneakers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/browse-products', {'category': 'sneakers'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/browse-products", {
  "category": "sneakers"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/browse-products", sandbase.Params{
	"category": "sneakers",
})
```

Same call via the path form: `POST /v1/api/stockx/browse-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page index.  |
| `sort` | string |  | Sort id as the site names it (getBrowseSorts).  |
| `limit` | number |  | Results per page (the web app uses 10, 20 or 40).  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |
| `filters` | array |  | Additional filters applied together with the category.  |
| `category` | string | yes | Level-1 category alias: sneakers, shoes, apparel, accessories, collectibles, electronics, trading-cards, ... Pattern: ^[a-z0-9][a-z0-9-]{0,79}$.  |
| `include_filters` | boolean |  | Also return the filter definitions and option counts for this slice (large).  |

## Details

Returns paginated product listings and pricing metadata for specific StockX categories such as sneakers, apparel, or collectibles. It requires a category alias and accepts optional parameters for regional market, sorting preferences, pagination limits, and facet filters. It can also return available facet counts and filter schemas for the requested category slice.

### Use cases

- Navigate top-selling inventory within a specific merchandise category like sneakers or streetwear.
- Monitor live bid and ask spread levels across high-volume items in US or UK markets.
- Collect product identifiers and URLs to feed downstream pricing and sales history pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/browse-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "sneakers"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | Level-1 category alias: sneakers, shoes, apparel, accessories, collectibles, electronics, trading-cards, ... Pattern: ^[a-z0-9][a-z0-9-]{0,79}$. |
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `filters` | array<string> | No | Additional filters applied together with the category. |
| `include_filters` | boolean | No | Also return the filter definitions and option counts for this slice (large). |
| `limit` | number | No | Results per page (the web app uses 10, 20 or 40). |
| `page` | number | No | 1-based page index. |
| `sort` | string | No | Sort id as the site names it (getBrowseSorts). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads_skipped": 0,
  "category": "sneakers",
  "country": "US",
  "currency": "USD",
  "filters": null,
  "filters_applied": [],
  "limit": 20,
  "next_page": 2,
  "observed_at_ms": 1797150616450,
  "page": 1,
  "page_count": 50,
  "products": [
    {
      "ask_levels": [
        {
          "count": 2566,
          "expected_delivery": null,
          "inventory_type": "STANDARD",
          "latest_delivery": null,
          "level": "standard",
          "lowest_ask": 256,
          "lowest_ask_with_fee": 270.95
        }
      ],
      "brand": "Jordan",
      "categories": [
        "sneakers"
      ],
      "description": "The Jordan 11 Retro Space Jam (2026) brings back a colorway tied to Michael Jordan’s on-screen footwear in the 1996 film Space Jam. Black, Varsity Royal, and...",
      "gender": "men",
      "highest_bid": 353,
      "highest_bid_updated_at": "2026-12-13T03:22:40Z",
      "id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e",
      "image_url": "https://images.stockx.com/images/Air-Jordan-11-Retro-Space-Jam-2026.jpg?fit=fill&bg=FFFFFF&w=140&h=100&fm=webp&auto=compress&q=90&dpr=2&trim=color&updated_at...",
      "listing_type": "STANDARD",
      "lowest_ask": 256,
      "lowest_ask_updated_at": "2026-12-13T07:13:02Z",
      "model": "Jordan 11 Retro",
      "primary_title": null,
      "product_category": "sneakers",
      "release_date": "2026-12-12",
      "secondary_title": null,
      "title": "Jordan 11 Retro Space Jam (2026)",
      "url": "https://stockx.com/air-jordan-11-retro-space-jam-2026",
      "url_key": "air-jordan-11-retro-space-jam-2026",
      "variant_count": 25,
      "variant_id": null,
      "variant_size": null
    }
  ],
  "result_count": 20,
  "seo": {
    "blurb": "Buy and Sell Sneakers on StockX. Every item is Verified by StockX or sent directly from a StockX Verified Seller.",
    "title": "Sneakers"
  },
  "sort": {
    "id": "most-active",
    "name": "Top Selling"
  },
  "total": 1000
}
```

### Response fields

| Field | Meaning |
|---|---|
| `products[].id` | Unique UUID identifying the product listing on StockX. |
| `products[].highest_bid` | Current highest active purchase bid in the currency specified by the top-level currency field. |
| `products[].release_date` | Initial retail launch date formatted as YYYY-MM-DD. |
| `products[].variant_count` | Total number of available product variations, such as different shoe sizes. |
| `page_count` | Total number of result pages available for the given category and filter configuration. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the data slice was captured. |

### Notes

- Pagination uses 1-based indexing via the page parameter, with result sizes controlled by limit (typically 10, 20, or 40).
- Set include_filters to true to discover valid filter keys and values, or query [stockx/browse-options](/apis/stockx/browse-options) for available sort attributes.
- For unstructured text queries instead of category navigation, use [stockx/search-products](/apis/stockx/search-products).
- Supported country parameters are US (USD pricing) and GB (GBP pricing).
- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/browse-products.json`](../../../catalog/models/stockx/browse-products.json) · Store page: https://www.sandbase.ai/model/stockx/browse-products
