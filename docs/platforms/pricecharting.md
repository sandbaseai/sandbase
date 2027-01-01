# PriceCharting API: 2 endpoints with pricing and code examples

Call 2 PriceCharting endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pricecharting/get-product`](../models/pricecharting/get-product.md) | Look up condition-specific market values and item metadata for video games and collectibles from PriceCharting using a product ID or URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=pricecharting%2Fget-product#inspect) |
| [`pricecharting/search-products`](../models/pricecharting/search-products.md) | When searching for collectibles or video game market prices by title or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pricecharting%2Fsearch-products#inspect) |

## Quick start

[Preview `pricecharting/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pricecharting%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pricecharting/get-product", "id": "3924"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
