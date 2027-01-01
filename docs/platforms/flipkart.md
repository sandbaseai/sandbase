# Flipkart API: 2 endpoints with pricing and code examples

Call 2 Flipkart endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`flipkart/product`](../models/flipkart/product.md) | Get detailed product specifications, pricing, stock status, seller ratings, and bank offers from Flipkart using a product ID. An optional… | $0.01 per call |
| [`flipkart/search`](../models/flipkart/search.md) | Search Flipkart product listings and retrieve prices, ratings, discounts, and item details. Accepts search keywords or category IDs along… | $0.01 per call |

## Quick start

[Preview `flipkart/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flipkart%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flipkart/product", "product_id": "MOBHQV9YCUG4ZQZK"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
