# Terabyteshop API: 4 endpoints with pricing and code examples

Call 4 Terabyteshop endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`terabyteshop-com-br/get-product`](../models/terabyteshop-com-br/get-product.md) | Current price and stock of a known product by product_id (from search_products or list_category) or by pasted terabyteshop.com.br/produto/… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=terabyteshop-com-br%2Fget-product#inspect) |
| [`terabyteshop-com-br/get-product-reviews`](../models/terabyteshop-com-br/get-product-reviews.md) | Reviews beyond the five embedded in get_product, or all reviews from offset 0. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=terabyteshop-com-br%2Fget-product-reviews#inspect) |
| [`terabyteshop-com-br/list-category`](../models/terabyteshop-com-br/list-category.md) | Browse a category or department when the caller has a category path or a pasted category URL rather than a search term. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=terabyteshop-com-br%2Flist-category#inspect) |
| [`terabyteshop-com-br/search-products`](../models/terabyteshop-com-br/search-products.md) | Find products by name, model or MPN and get their product_id and slug for get_product and get_product_reviews. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=terabyteshop-com-br%2Fsearch-products#inspect) |

## Quick start

[Preview `terabyteshop-com-br/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=terabyteshop-com-br%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "terabyteshop-com-br/get-product", "product_id": "36287"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
