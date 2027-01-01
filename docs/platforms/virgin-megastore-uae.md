# Virgin Megastore UAE API: 5 endpoints with pricing and code examples

Call 5 Virgin Megastore UAE endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`virginmegastore-ae/get-product`](../models/virginmegastore-ae/get-product.md) | Get price, stock status and delivery promise for a known SKU (from search_products or suggest_products) or a pasted product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virginmegastore-ae%2Fget-product#inspect) |
| [`virginmegastore-ae/list-category`](../models/virginmegastore-ae/list-category.md) | Get paginated product listings, metadata, and category breadcrumbs for a category code. Control output with page, page size, and sort… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virginmegastore-ae%2Flist-category#inspect) |
| [`virginmegastore-ae/list-stores`](../models/virginmegastore-ae/list-stores.md) | List Virgin Megastore retail branch names, street addresses, and phone numbers across the UAE, with optional filtering by emirate. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virginmegastore-ae%2Flist-stores#inspect) |
| [`virginmegastore-ae/search-products`](../models/virginmegastore-ae/search-products.md) | Find products by keyword and get their SKU codes for get_product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virginmegastore-ae%2Fsearch-products#inspect) |
| [`virginmegastore-ae/suggest-products`](../models/virginmegastore-ae/suggest-products.md) | Resolve a product name or partial term to SKU codes cheaply before calling get_product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virginmegastore-ae%2Fsuggest-products#inspect) |

## Quick start

[Preview `virginmegastore-ae/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=virginmegastore-ae%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "virginmegastore-ae/get-product", "product_code": "1156209"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
