# SHEIN API: 2 endpoints with pricing and code examples

Call 2 SHEIN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`shein/product`](../models/shein/product.md) | Look up comprehensive product details for a SHEIN US catalog item using its product ID. Get pricing, stock counts, size variants,… | [variable (reference: $0.0048)](https://sandbaseai.github.io/cli/?model=shein%2Fproduct#inspect) |
| [`shein/search`](../models/shein/search.md) | Search the SHEIN US catalog by keyword to retrieve product listings with prices, stock status, ratings, and image links. | [variable (reference: $0.0048)](https://sandbaseai.github.io/cli/?model=shein%2Fsearch#inspect) |

## Quick start

[Preview `shein/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=shein%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shein/product", "productId": "462679564"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
