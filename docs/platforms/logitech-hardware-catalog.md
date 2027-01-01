# Logitech Hardware Catalog API: 4 endpoints with pricing and code examples

Call 4 Logitech Hardware Catalog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`logitech/get-product`](../models/logitech/get-product.md) | Extracting price, stock availability, SKU/product ID, category, keywords, rating, and images for a Logitech product page or slug. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=logitech%2Fget-product#inspect) |
| [`logitech/list-categories`](../models/logitech/list-categories.md) | List Logitech hardware categories with slugs, names, descriptions, and store URLs. Filter segments using a search query and restrict… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=logitech%2Flist-categories#inspect) |
| [`logitech/list-category-products`](../models/logitech/list-category-products.md) | Retrieving the ordered list of Logitech product slugs and URLs in a category like mice, keyboards, or webcams. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=logitech%2Flist-category-products#inspect) |
| [`logitech/search-catalog`](../models/logitech/search-catalog.md) | Finding Logitech product slugs and canonical URLs across the full hardware catalog. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=logitech%2Fsearch-catalog#inspect) |

## Quick start

[Preview `logitech/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=logitech%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "logitech/get-product", "slug": "mx-mechanical"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
