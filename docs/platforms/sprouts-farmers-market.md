# Sprouts Farmers Market API: 2 endpoints with pricing and code examples

Call 2 Sprouts Farmers Market endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sprouts/product`](../models/sprouts/product.md) | Get a Sprouts Farmers Market product by URL with name, price, size, description and store availability. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=sprouts%2Fproduct#inspect) |
| [`sprouts/search`](../models/sprouts/search.md) | Search Sprouts Farmers Market grocery products by keyword with name, price, size and product URL, optionally for a store. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=sprouts%2Fsearch#inspect) |

## Quick start

[Preview `sprouts/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sprouts%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sprouts/product", "url": "https://shop.sprouts.com/store/sprouts/products/120137222-grazeful-dairy-grassfed-whole-a2-a2-milk-2-gal"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
