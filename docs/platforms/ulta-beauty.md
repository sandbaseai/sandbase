# Ulta Beauty API: 2 endpoints with pricing and code examples

Call 2 Ulta Beauty endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ulta/get-product`](../models/ulta/get-product.md) | Price, shades, ingredients or rating summary of a known Ulta product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ulta%2Fget-product#inspect) |
| [`ulta/search-products`](../models/ulta/search-products.md) | Find Ulta products for a keyword, brand or need and compare prices and ratings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ulta%2Fsearch-products#inspect) |

## Quick start

[Preview `ulta/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ulta%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ulta/get-product", "product_id": "pimprod2020265"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
