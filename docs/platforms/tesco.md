# Tesco API: 2 endpoints with pricing and code examples

Call 2 Tesco endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tesco/product`](../models/tesco/product.md) | Retrieve product specifications, pricing, nutrition facts, and customer reviews from Tesco stores using a product identifier. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=tesco%2Fproduct#inspect) |
| [`tesco/search`](../models/tesco/search.md) | Search Tesco grocery stores across multiple regions to retrieve product listings, current prices, promotional offers, and customer ratings. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=tesco%2Fsearch#inspect) |

## Quick start

[Preview `tesco/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tesco%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tesco/product", "product_id": "254656543"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
