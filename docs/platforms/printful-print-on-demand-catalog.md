# Printful Print-on-Demand Catalog API: 4 endpoints with pricing and code examples

Call 4 Printful Print-on-Demand Catalog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`printful/get-product`](../models/printful/get-product.md) | Retrieving SKU variants, base fulfillment pricing, stock availability, and print techniques for a Printful product ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=printful%2Fget-product#inspect) |
| [`printful/list-categories`](../models/printful/list-categories.md) | Discovering top-level and sub-category IDs in Printful's print-on-demand catalog. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=printful%2Flist-categories#inspect) |
| [`printful/list-countries`](../models/printful/list-countries.md) | Checking supported Printful shipping destination country codes, regions, and state counts. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=printful%2Flist-countries#inspect) |
| [`printful/search-products`](../models/printful/search-products.md) | Finding Printful product IDs, brands, models, techniques, and variant counts by keyword, category, brand, or product type. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=printful%2Fsearch-products#inspect) |

## Quick start

[Preview `printful/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=printful%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "printful/get-product", "product_id": 71}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
