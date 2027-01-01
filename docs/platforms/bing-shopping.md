# Bing Shopping API: 2 endpoints with pricing and code examples

Call 2 Bing Shopping endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bing-shopping/product`](../models/bing-shopping/product.md) | Get a Bing Shopping product by product token with title, specifications, rating, reviews and offers from each merchant. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=bing-shopping%2Fproduct#inspect) |
| [`bing-shopping/search`](../models/bing-shopping/search.md) | Search Bing Shopping by keyword: product title, price, old price, seller, rating, reviews and shipping, with market and filter options. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=bing-shopping%2Fsearch#inspect) |

## Quick start

[Preview `bing-shopping/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bing-shopping%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bing-shopping/product", "product_token": "<product_token>"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
