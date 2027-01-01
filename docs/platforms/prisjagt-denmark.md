# Prisjagt Denmark API: 6 endpoints with pricing and code examples

Call 6 Prisjagt Denmark endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`prisjagt-dk/get-product`](../models/prisjagt-dk/get-product.md) | The current lowest price and full offer list for one known product id or product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjagt-dk%2Fget-product#inspect) |
| [`prisjagt-dk/list-category`](../models/prisjagt-dk/list-category.md) | Browse a whole category rather than search by text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjagt-dk%2Flist-category#inspect) |
| [`prisjagt-dk/price-history`](../models/prisjagt-dk/price-history.md) | Past prices of a known product id, to judge whether today's lowest price is a good one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjagt-dk%2Fprice-history#inspect) |
| [`prisjagt-dk/product-reviews`](../models/prisjagt-dk/product-reviews.md) | What buyers say about a known product id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjagt-dk%2Fproduct-reviews#inspect) |
| [`prisjagt-dk/search-products`](../models/prisjagt-dk/search-products.md) | Search Prisjagt.dk product listings by text query and brand. Get product cards with lowest DKK prices, merchant offer counts, user… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjagt-dk%2Fsearch-products#inspect) |
| [`prisjagt-dk/suggest`](../models/prisjagt-dk/suggest.md) | Resolve an ambiguous or partial product name to candidate product ids before search_products or get_product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prisjagt-dk%2Fsuggest#inspect) |

## Quick start

[Preview `prisjagt-dk/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=prisjagt-dk%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "prisjagt-dk/get-product", "product_id": 14127380}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
