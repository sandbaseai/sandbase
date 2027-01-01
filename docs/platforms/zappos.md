# Zappos API: 2 endpoints with pricing and code examples

Call 2 Zappos endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zappos/product`](../models/zappos/product.md) | Check sizes, widths or colors in stock, prices per color, or the return policy for a Zappos product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zappos%2Fproduct#inspect) |
| [`zappos/search`](../models/zappos/search.md) | Find Zappos products and their prices or ratings, or get a product_id for product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zappos%2Fsearch#inspect) |

## Quick start

[Preview `zappos/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zappos%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zappos/product", "product_id": "10073436"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
