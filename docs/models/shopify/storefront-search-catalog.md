# Shopify Storefront Search Catalog API: pricing, parameters and code examples

`shopify/storefront-search-catalog` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search products in a Shopify store by store_domain and query, or leave query empty to browse.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/storefront-search-catalog", "store_domain": "www.lemsshoes.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/storefront-search-catalog', {'store_domain': 'www.lemsshoes.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("shopify/storefront-search-catalog", {
  "store_domain": "www.lemsshoes.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "shopify/storefront-search-catalog", sandbase.Params{
	"store_domain": "www.lemsshoes.com",
})
```

Same call via the path form: `POST /v1/api/shopify/storefront-search-catalog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Number of products per page, from 1 to 250. Shopify defaults to 10.  |
| `query` | string |  | What are you looking for? For example: `trail shoes`. Leave empty to browse the store.  |
| `cursor` | string |  | For the next page, paste pagination.cursor from the previous response and keep the same search and filters.  |
| `intent` | string |  | Optional shopping preferences or intended use.  |
| `region` | string |  | Buyer's state, province or region, such as CA.  |
| `country` | string |  | Buyer's two-letter country code, such as US, CA or GB, for localized results.  |
| `filters` | object |  | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150.  |
| `currency` | string |  | Three-letter currency code, such as USD, CAD or GBP.  |
| `language` | string |  | Preferred language tag, such as en or en-US.  |
| `postal_code` | string |  | Buyer's postal or ZIP code for localized results.  |
| `store_domain` | string | yes | Store domain, such as `www.lemsshoes.com`. Enter the canonical hostname without https://, a path or port.  |

## Details

This API retrieves product listings, collections, variants, pricing, and availability from a target Shopify store. It requires the canonical store domain and supports optional keywords, pagination cursors, buyer localization details, and structured filters. When no search query is specified, it returns a browse catalog of products.

### Use cases

- Displaying a searchable storefront catalog within an external mobile application or web portal.
- Monitoring competitor pricing and variant inventory changes across public Shopify merchants.
- Constructing localized shopping carts using direct variant checkout URLs.
- Aggregating structured product taxonomies, options, and media for retail search engines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/storefront-search-catalog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"store_domain": "www.lemsshoes.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `store_domain` | string | Yes | Store domain, such as `www.lemsshoes.com`. Enter the canonical hostname without https://, a path or port. |
| `query` | string | No | What are you looking for? For example: `trail shoes`. Leave empty to browse the store. |
| `country` | string | No | Buyer's two-letter country code, such as US, CA or GB, for localized results. |
| `limit` | number | No | Number of products per page, from 1 to 250. Shopify defaults to 10. |
| `currency` | string | No | Three-letter currency code, such as USD, CAD or GBP. |
| `language` | string | No | Preferred language tag, such as en or en-US. |
| `cursor` | string | No | For the next page, paste pagination.cursor from the previous response and keep the same search and filters. |
| `region` | string | No | Buyer's state, province or region, such as CA. |
| `postal_code` | string | No | Buyer's postal or ZIP code for localized results. |
| `intent` | string | No | Optional shopping preferences or intended use. |
| `filters` | object | No | Advanced filters, such as {"available":true,"price":{"max":15000}}. Price amounts use minor currency units: 15000 means USD 150. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "messages": [],
  "pagination": {
    "cursor": "eyJncmFwaHFsX2N1cnNvciI6ImV5SndZV2RsSWpveUxDSnNZWE4wWDJsa0lqb3lORGszTWpjeE56a3hOamMwTENKeVpYWmxjbk5sSWpwMGNuVmxMQ0p2Wm1aelpYUWlPamw5IiwicGFnZSI6Mn0=",
    "has_next_page": true
  },
  "products": [
    {
      "categories": [
        {
          "taxonomy": "shopify",
          "value": "gid://shopify/TaxonomyCategory/aa-8"
        }
      ],
      "collections": [
        {
          "description": {
            "html": "Welcome to the complete collection of Lems men's minimalist footwear, where style meets natural foot health. Every pair of our men's shoes, from casual sneak..."
          },
          "handle": "all-mens-products",
          "id": "gid://shopify/Collection/40522055738",
          "title": "All Men's Shoes & Boots"
        }
      ],
      "description": {
        "html": "This classic boat-style shoe is designed for both style and comfort, perfect for everything from casual strolls around town to more polished, dressy occasion..."
      },
      "gift_card": false,
      "handle": "mens-mariner",
      "id": "gid://shopify/Product/1306374701114",
      "list_price_range": {
        "max": {
          "amount": 14500,
          "currency": "USD"
        },
        "min": {
          "amount": 14500,
          "currency": "USD"
        }
      },
      "media": [
        {
          "alt_text": "Desert (Final Sale)",
          "type": "image",
          "url": "https://cdn.shopify.com/s/files/1/0076/8812/6522/files/desert-3qtrpair.jpg?v=1773210315"
        }
      ],
      "options": [
        {
          "name": "Color",
          "values": [
            {
              "label": "Desert (Final Sale)"
            }
          ]
        }
      ],
      "price_range": {
        "max": {
          "amount": 7250,
          "currency": "USD"
        },
        "min": {
          "amount": 7250,
          "currency": "USD"
        }
      },
      "tags": [
        "Blue"
      ],
      "title": "Men's Mariner",
      "url": "https://www.lemsshoes.com/products/mens-mariner",
      "variants": [
        {
          "availability": {
            "available": true
          },
          "checkout_url": "https://lemsshoes.myshopify.com/cart/23418598195258:1",
          "description": {
            "html": "This classic boat-style shoe is designed for both style and comfort, perfect for everything from casual strolls around town to more polished, dressy occasion..."
          },
          "id": "gid://shopify/ProductVariant/23418598195258",
          "list_price": {
            "amount": 14500,
            "currency": "USD"
          },
          "media": [
            {
              "alt_text": "Desert (Final Sale)",
              "type": "image",
              "url": "https://cdn.shopify.com/s/files/1/0076/8812/6522/files/desert-rightoutside.jpg?v=1773210315"
            }
          ],
          "options": [
            {
              "label": "Desert (Final Sale)",
              "name": "Color"
            }
          ],
          "price": {
            "amount": 7250,
            "currency": "USD"
          },
          "requires": {
            "shipping": true
          },
          "sku": "LEMS51-045M",
          "title": "Desert (Final Sale) / 4.5"
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `pagination.cursor` | An opaque string token used to request the next page of catalog results. |
| `pagination.has_next_page` | A boolean indicating whether additional items are available after the current page. |
| `products[].id` | The unique Shopify global product identifier in GID format. |
| `products[].collections[].handle` | The URL-friendly slug identifying the collection to which the product belongs. |
| `products[].options[].values[].label` | The display label for an individual product variant option, such as size or color. |
| `products[].variants[].checkout_url` | A direct URL to add the specific variant to a Shopify cart and proceed to checkout. |
| `products[].variants[].availability.available` | A boolean flag indicating whether the specific variant is currently in stock. |

### Notes

- Supply `store_domain` as a clean canonical hostname without protocols (https://), trailing paths, or ports.
- Pagination relies on passing the returned `pagination.cursor` value into the subsequent request while keeping the remaining parameters identical.
- To look up specific individual items instead of running a search, consider using [shopify/storefront-lookup-catalog](/apis/shopify/storefront-lookup-catalog).
- Data comes from Shopify and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/storefront-search-catalog.json`](../../../catalog/models/shopify/storefront-search-catalog.json) · Store page: https://www.sandbase.ai/model/shopify/storefront-search-catalog
