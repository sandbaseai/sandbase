# Sephora API: 3 endpoints with pricing and code examples

Call 3 Sephora endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sephora/category-products`](../models/sephora/category-products.md) | Browse a Sephora category by id from `search_products` categories or a previous listing. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sephora%2Fcategory-products#inspect) |
| [`sephora/get-product`](../models/sephora/get-product.md) | Price, variants, stock and rating summary for one Sephora product (`P…` id or a sephora.com/product/ URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sephora%2Fget-product#inspect) |
| [`sephora/search-products`](../models/sephora/search-products.md) | Find Sephora products for a keyword, brand or product type; take `product_id` to `get_product` for variants and stock. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sephora%2Fsearch-products#inspect) |

## Quick start

[Preview `sephora/category-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sephora%2Fcategory-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sephora/category-products", "category_id": "cat60049"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
