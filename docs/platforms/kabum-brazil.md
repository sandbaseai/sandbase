# KaBuM! Brazil API: 3 endpoints with pricing and code examples

Call 3 KaBuM! Brazil endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kabum-com-br/get-product`](../models/kabum-com-br/get-product.md) | Reading a specific KaBuM! | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kabum-com-br%2Fget-product#inspect) |
| [`kabum-com-br/list-category-products`](../models/kabum-com-br/list-category-products.md) | Listing products in a specific KaBuM! | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kabum-com-br%2Flist-category-products#inspect) |
| [`kabum-com-br/search-products`](../models/kabum-com-br/search-products.md) | Searching Brazilian hardware, PC components, peripherals, or electronics listings and pricing on KaBuM! | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kabum-com-br%2Fsearch-products#inspect) |

## Quick start

[Preview `kabum-com-br/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kabum-com-br%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kabum-com-br/get-product", "product": "520368"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
