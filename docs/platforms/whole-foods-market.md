# Whole Foods Market API: 2 endpoints with pricing and code examples

Call 2 Whole Foods Market endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`whole-foods/product`](../models/whole-foods/product.md) | Get a Whole Foods Market product by URL with name, brand, price, size, ingredients, nutrition and dietary labels. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=whole-foods%2Fproduct#inspect) |
| [`whole-foods/search`](../models/whole-foods/search.md) | Search Whole Foods Market grocery products by keyword with name, brand, price, size and product URL, optionally for a store. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=whole-foods%2Fsearch#inspect) |

## Quick start

[Preview `whole-foods/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=whole-foods%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "whole-foods/product", "url": "https://www.wholefoodsmarket.com/product/clover-sonoma-organic-milk-32-fz-b019p8vdyy"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
