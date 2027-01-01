# OTTO API: 2 endpoints with pricing and code examples

Call 2 OTTO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`otto-de/get-product`](../models/otto-de/get-product.md) | Price, availability, seller or rating of an OTTO product from a pasted otto.de product url or from a search_products item. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=otto-de%2Fget-product#inspect) |
| [`otto-de/search-products`](../models/otto-de/search-products.md) | Find OTTO products for a query, category, brand or seller, or page through a pasted otto.de search or category url. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=otto-de%2Fsearch-products#inspect) |

## Quick start

[Preview `otto-de/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=otto-de%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "otto-de/get-product", "product_id": "1201760458"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
