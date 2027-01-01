# Tweakers Pricewatch API: 2 endpoints with pricing and code examples

Call 2 Tweakers Pricewatch endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tweakers/product`](../models/tweakers/product.md) | Comparing Dutch shop prices, shipping costs and delivery times for one product found with search or pasted as a tweakers.net/pricewatch URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tweakers%2Fproduct#inspect) |
| [`tweakers/search`](../models/tweakers/search.md) | Finding products sold in the Netherlands and their lowest prices by keyword, then narrowing: call once, pick a category from `categories`… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tweakers%2Fsearch#inspect) |

## Quick start

[Preview `tweakers/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tweakers%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tweakers/product", "product_id": 1978140}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
