# Google Shopping API: 3 endpoints with pricing and code examples

Call 3 Google Shopping endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`google-shopping/immersive-product`](../models/google-shopping/immersive-product.md) | Get the full Google Shopping product view by page token: specifications, ratings, reviews and offers from each store with price and… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-shopping%2Fimmersive-product#inspect) |
| [`google-shopping/product`](../models/google-shopping/product.md) | One Google Shopping product's merchant offers, prices, specifications, reviews and related products. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-shopping%2Fproduct#inspect) |
| [`google-shopping/search`](../models/google-shopping/search.md) | Search Google Shopping by keyword: product title, price, old price, store, rating, reviews, delivery and product ID, with price, sort and… | [$0.015 per call](https://sandbaseai.github.io/cli/?model=google-shopping%2Fsearch#inspect) |

## Quick start

[Preview `google-shopping/immersive-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=google-shopping%2Fimmersive-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-shopping/immersive-product", "page_token": "<page_token>"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
