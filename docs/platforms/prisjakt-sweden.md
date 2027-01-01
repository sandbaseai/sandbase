# Prisjakt Sweden API: 7 endpoints with pricing and code examples

Call 7 Prisjakt Sweden endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`prisjakt-nu/get-price-history`](../models/prisjakt-nu/get-price-history.md) | Judging whether a current price is a good deal or when a product was cheapest. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Fget-price-history#inspect) |
| [`prisjakt-nu/get-product`](../models/prisjakt-nu/get-product.md) | Comparing retailer offers and prices, or reading the specification table, for a product found with search_products or suggest. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Fget-product#inspect) |
| [`prisjakt-nu/get-product-reviews`](../models/prisjakt-nu/get-product-reviews.md) | Reading what Swedish buyers say about a product; combine with get_product for prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Fget-product-reviews#inspect) |
| [`prisjakt-nu/get-store`](../models/prisjakt-nu/get-store.md) | Checking a retailer seen in get_product offers before buying. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Fget-store#inspect) |
| [`prisjakt-nu/list-category`](../models/prisjakt-nu/list-category.md) | Browsing a category's products ranked by popularity or price instead of searching by keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Flist-category#inspect) |
| [`prisjakt-nu/search-products`](../models/prisjakt-nu/search-products.md) | Finding Swedish products and their lowest prices by keyword, model code or EAN; take `product_id` from `product` items into get_product… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Fsearch-products#inspect) |
| [`prisjakt-nu/suggest`](../models/prisjakt-nu/suggest.md) | Resolving a vague or partial product name to concrete product ids or a better search phrase before searching. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjakt-nu%2Fsuggest#inspect) |

## Quick start

[Preview `prisjakt-nu/get-price-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=prisjakt-nu%2Fget-price-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "prisjakt-nu/get-price-history", "product_id": 12105524}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
