# Micro Center US API: 5 endpoints with pricing and code examples

Call 5 Micro Center US endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`microcenter/get-product`](../models/microcenter/get-product.md) | One known product id (from search results, a SKU lookup or a microcenter.com/product/ URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=microcenter%2Fget-product#inspect) |
| [`microcenter/get-reviews`](../models/microcenter/get-reviews.md) | After search_products or get_product, when the review text, ratings or recommendation counts for a product id are needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=microcenter%2Fget-reviews#inspect) |
| [`microcenter/list-stores`](../models/microcenter/list-stores.md) | To find the store_id for a city before calling search_products, lookup_by_sku or get_product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=microcenter%2Flist-stores#inspect) |
| [`microcenter/lookup-by-sku`](../models/microcenter/lookup-by-sku.md) | You know the 6-digit SKU and need the current price/stock at a specific store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=microcenter%2Flookup-by-sku#inspect) |
| [`microcenter/search-products`](../models/microcenter/search-products.md) | Search Micro Center products by query or category facet and store ID. Get matching items with current prices, stock counts, and pickup… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=microcenter%2Fsearch-products#inspect) |

## Quick start

[Preview `microcenter/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=microcenter%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microcenter/get-product", "product_id": "692369", "store_id": "101"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
