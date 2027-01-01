# Coolblue Netherlands API: 2 endpoints with pricing and code examples

Call 2 Coolblue Netherlands endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coolblue-nl/product`](../models/coolblue-nl/product.md) | Get a Coolblue.nl product by product number or URL: name, brand, EUR price and list price, stock state and delivery promise, rating (1-10)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coolblue-nl%2Fproduct#inspect) |
| [`coolblue-nl/search`](../models/coolblue-nl/search.md) | Find Coolblue products and their product_id for product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coolblue-nl%2Fsearch#inspect) |

## Quick start

[Preview `coolblue-nl/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coolblue-nl%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coolblue-nl/product", "product_id": 949371}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
