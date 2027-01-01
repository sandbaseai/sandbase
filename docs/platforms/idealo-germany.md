# idealo Germany API: 6 endpoints with pricing and code examples

Call 6 idealo Germany endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`idealo-de/categories`](../models/idealo-de/categories.md) | Browse or resolve category ids for search_products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=idealo-de%2Fcategories#inspect) |
| [`idealo-de/lookup-items`](../models/idealo-de/lookup-items.md) | Refresh prices for several known product ids or offer keys in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=idealo-de%2Flookup-items#inspect) |
| [`idealo-de/product`](../models/idealo-de/product.md) | Details for a product id from search_products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=idealo-de%2Fproduct#inspect) |
| [`idealo-de/product-offers`](../models/idealo-de/product-offers.md) | After search_products or product, to see every merchant's price and shipping for a product id, or to find a specific merchant's (shop_id)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=idealo-de%2Fproduct-offers#inspect) |
| [`idealo-de/search-products`](../models/idealo-de/search-products.md) | Start here with a query (optionally a category_id from categories or suggest). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=idealo-de%2Fsearch-products#inspect) |
| [`idealo-de/suggest`](../models/idealo-de/suggest.md) | Resolve a vague term to a category_id or a product before search_products. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=idealo-de%2Fsuggest#inspect) |

## Quick start

[Preview `idealo-de/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=idealo-de%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "idealo-de/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
