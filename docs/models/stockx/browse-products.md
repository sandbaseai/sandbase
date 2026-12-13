# StockX Browse Products API: pricing, parameters and code examples

`stockx/browse-products` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Walk a catalogue slice by category, brand, size, price range or gender instead of free text.

## Pricing

- **$0.01 per call** (USD)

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

Browse a StockX category (sneakers, shoes, apparel, accessories, collectibles, ...) with the site's filters and sorts; optionally returns the available filter definitions with counts.

### When to use

Walk a catalogue slice by category, brand, size, price range or gender instead of free text. Filter ids and values come from the `filters` of a previous call made with include_filters true (for example brand -> 'Jordan', mens-shoe-size -> 'US M 10', lowest-ask-range -> 'range(100|300)').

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads_skipped": 0,
  "category": "sneakers",
  "country": "US",
  "currency": "USD",
  "filters": null,
  "filters_applied": [
    {
      "id": "brand",
      "values": [
        "Jordan"
      ]
    }
  ],
  "limit": 5,
  "next_page": 2,
  "observed_at_ms": 1791622319476,
  "page": 1,
  "page_count": 200,
  "products": [
    {
      "ask_levels": [
        {
          "count": 649,
          "expected_delivery": null,
          "inventory_type": "DFS",
          "latest_delivery": null,
          "level": "standard",
          "lowest_ask": 322,
          "lowest_ask_with_fee": 337.55
        }
      ],
      "brand": "Jordan",
      "categories": [
        "sneakers"
      ],
      "description": "The Jordan 4 Retro London gives the AJ4 a look shaped by the city in its name. Dark Smoke Grey suede and textured overlays create a worn, concrete inspired a...",
      "gender": "men",
      "highest_bid": 735,
      "highest_bid_updated_at": "2026-10-06T02:23:27Z",
      "id": "01a03f66-f332-702b-803f-c3141b318ae5",
      "image_url": "https://images.stockx.com/images/Air-Jordan-4-Retro-London.jpg?fit=fill&bg=FFFFFF&w=140&h=100&fm=webp&auto=compress&q=90&dpr=2&trim=color&updated_at=1790958883",
      "listing_type": "STANDARD",
      "lowest_ask": 322,
      "lowest_ask_updated_at": "2026-10-09T04:24:22Z",
      "model": "Jordan 4 Retro",
      "primary_title": null,
      "product_category": "sneakers",
      "release_date": "2026-09-12",
      "secondary_title": null,
      "title": "Jordan 4 Retro London",
      "url": "https://stockx.com/air-jordan-4-retro-london",
      "url_key": "air-jordan-4-retro-london",
      "variant_count": 25,
      "variant_id": null,
      "variant_size": null
    }
  ],
  "result_count": 5,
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

### Notes

- Data comes from StockX through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/browse-products.json`](../../../catalog/models/stockx/browse-products.json) · Store page: https://www.sandbase.ai/model/stockx/browse-products
