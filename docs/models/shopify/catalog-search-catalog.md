# Shopify Catalog Search Catalog API: pricing, parameters and code examples

`shopify/catalog-search-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search products across Shopify merchants by query, such as trail running shoes under $150.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/catalog-search-catalog"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/catalog-search-catalog', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("shopify/catalog-search-catalog", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "shopify/catalog-search-catalog", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/shopify/catalog-search-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `like` | array |  | Advanced similarity search instead of, or alongside, query. Provide up to two items as {"id":"gid://shopify/..."} or {"image":{"content_type":"image/jpeg","data":"<base64>"}}.  |
| `view` | string |  | Advanced Shopify output view. Leave empty for the default representation.  |
| `limit` | number |  | Number of products per page, from 1 to 50. Shopify defaults to 10.  |
| `query` | string |  | What are you looking for? For example: `trail running shoes`. Required unless using like for similarity search.  |
| `cursor` | string |  | For the next page, paste pagination.cursor from the previous response and keep the same search and filters.  |
| `intent` | string |  | Optional shopping preferences or intended use.  |
| `region` | string |  | Buyer's state, province or region, such as CA.  |
| `country` | string |  | Buyer's two-letter country code, such as US, CA or GB, for localized results.  |
| `filters` | object |  | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150.  |
| `currency` | string |  | Three-letter currency code, such as USD, CAD or GBP.  |
| `language` | string |  | Preferred language tag, such as en or en-US.  |
| `catalog_id` | string |  | Optional saved Shopify catalog ID to restrict the search.  |
| `postal_code` | string |  | Buyer's postal or ZIP code for localized results.  |

## Details

This API searches products across Shopify merchants and returns product records, merchant details, variant options, and ratings. It requires a text query or similarity search inputs, with optional parameters for pagination, currency, and geographical filtering.

### Use cases

- Search for specific products across multiple merchant catalogs using keyword queries.
- Filter multi-merchant search results by country, region, and currency for localized shopping.
- Locate product variants within target price thresholds.
- Retrieve merchant product URLs, media, and checkout links for e-commerce integrations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/catalog-search-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "trail running shoes"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | No | What are you looking for? For example: `trail running shoes`. Required unless using like for similarity search. |
| `country` | string | No | Buyer's two-letter country code, such as US, CA or GB, for localized results. |
| `limit` | number | No | Number of products per page, from 1 to 50. Shopify defaults to 10. |
| `currency` | string | No | Three-letter currency code, such as USD, CAD or GBP. |
| `language` | string | No | Preferred language tag, such as en or en-US. |
| `cursor` | string | No | For the next page, paste pagination.cursor from the previous response and keep the same search and filters. |
| `region` | string | No | Buyer's state, province or region, such as CA. |
| `postal_code` | string | No | Buyer's postal or ZIP code for localized results. |
| `intent` | string | No | Optional shopping preferences or intended use. |
| `filters` | object | No | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150. |
| `like` | array<string> | No | Advanced similarity search instead of, or alongside, query. Provide up to two items as {"id":"gid://shopify/..."} or {"image":{"content_type":"image/jpeg","data":"<base64>"}}. |
| `catalog_id` | string | No | Optional saved Shopify catalog ID to restrict the search. |
| `view` | string | No | Advanced Shopify output view. Leave empty for the default representation. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "messages": [],
  "pagination": {
    "cursor": "eyJvZmZzZXQiOjEwLCJ0b3RhbF9jb3VudCI6NjU2LCJyZXR1cm5lZCI6MTB9",
    "has_next_page": true,
    "total_count": 656
  },
  "products": [
    {
      "description": {
        "plain": "<p> Stay nimble on the path in the HOKA Speedgoat 7! This speedy           trailblazer combines responsive cushioning and aggressive                  tractio..."
      },
      "handle": "hoka-speedgoat-7-mens-black-white",
      "id": "gid://shopify/p/3GmGe01iPiPdqsYphKg2VO",
      "media": [
        {
          "alt_text": "HOKA Speedgoat 7 Men's Black/White",
          "height": 2084,
          "preview": {
            "height": 2084,
            "url": "https://cdn.shopify.com/s/files/1/2006/8755/files/044183_3.jpg",
            "width": 2084
          },
          "type": "image",
          "url": "https://cdn.shopify.com/s/files/1/2006/8755/files/044183_3.jpg",
          "width": 2084
        }
      ],
      "metadata": {
        "top_features": [
          "Aggressive Vibram Megagrip lugs: Delivers superior traction on technical trails for confident footing"
        ],
        "unique_selling_points": [
          "Combines Hoka's trusted cushioning with aggressive Vibram Megagrip lugs and a breathable woven upper for superior trail performance."
        ]
      },
      "options": [
        {
          "name": "Color",
          "values": [
            {
              "label": "Bay Leaf / Sea Glass"
            }
          ]
        }
      ],
      "price_range": {
        "max": {
          "amount": 16495,
          "currency": "USD"
        },
        "min": {
          "amount": 16495,
          "currency": "USD"
        }
      },
      "rating": {
        "count": 45,
        "scale_max": 5,
        "scale_min": 1,
        "value": 4.8
      },
      "title": "HOKA Speedgoat 7 Men's Black/White",
      "variants": [
        {
          "availability": {
            "available": true
          },
          "checkout_url": "https://www.holabirdsports.com/buy/45991774781630:1?ucp/version=2026-08-25&attribution/utm_source=shopify&attribution/utm_medium=catalog&attribution/click_id...",
          "condition": [
            "new"
          ],
          "description": {
            "plain": "<p> Stay nimble on the path in the HOKA Speedgoat 7! This speedy           trailblazer combines responsive cushioning and aggressive                  tractio..."
          },
          "eligible": {
            "native_checkout": false
          },
          "handle": "hoka-speedgoat-7-mens-black-white",
          "id": "gid://shopify/ProductVariant/45991774781630",
          "list_price": {
            "amount": 16500,
            "currency": "USD"
          },
          "media": [
            {
              "alt_text": "HOKA Speedgoat 7 Men's Black/White",
              "height": 2084,
              "preview": {
                "height": 2084,
                "url": "https://cdn.shopify.com/s/files/1/2006/8755/files/044183_3.jpg",
                "width": 2084
              },
              "type": "image",
              "url": "https://cdn.shopify.com/s/files/1/2006/8755/files/044183_3.jpg",
              "width": 2084
            }
          ],
          "price": {
            "amount": 16495,
            "currency": "USD"
          },
          "rating": {
            "count": 6,
            "scale_max": 5,
            "scale_min": 1,
            "value": 5
          },
          "seller": {
            "domain": "holabird-shopify-dev.myshopify.com",
            "id": "gid://shopify/Shop/20068755",
            "links": [
              {
                "type": "privacy_policy",
                "url": "https://checkout.shopify.com/20068755/policies/84738058.html"
              }
            ],
            "name": "Holabird Sports",
            "url": "https://www.holabirdsports.com"
          },
          "seller_product_id": "gid://shopify/Product/8695217848510",
          "source": "shopify",
          "title": "HOKA Speedgoat 7 Men's Black/White",
          "url": "https://www.holabirdsports.com/products/hoka-speedgoat-7-mens-black-white?variant=45991774781630&_gsid=RSYQmaatzSdw&utm_source=shopify&utm_medium=catalog"
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `pagination.cursor` | An opaque string token to pass into the cursor parameter for fetching the next page of results. |
| `pagination.has_next_page` | A boolean indicating whether additional result pages are available. |
| `pagination.total_count` | The estimated total number of products matching the search query. |
| `products[].id` | The unique global Shopify identifier for the product. |
| `products[].title` | The product display title. |
| `products[].price_range.min.amount` | The lowest price among product variants in minor currency units (for example, 16495 represents 164.95). |
| `products[].rating.value` | The average review score for the product based on scale_min and scale_max. |
| `products[].variants[].seller.name` | The commercial name of the merchant offering the variant. |
| `products[].variants[].checkout_url` | A direct URL to initiate a purchase checkout for the specific product variant. |

### Notes

- Pagination is cursor-based; include the returned `pagination.cursor` value in subsequent requests while keeping original query parameters identical.
- Results represent estimated matches rather than an exhaustive store inventory; for individual product retrieval, use [shopify/catalog-lookup-catalog](/apis/shopify/catalog-lookup-catalog).
- Data comes from Shopify and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/catalog-search-catalog.json`](../../../catalog/models/shopify/catalog-search-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/catalog-search-catalog
