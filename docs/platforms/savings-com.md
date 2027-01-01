# Savings.com API: 2 endpoints with pricing and code examples

Call 2 Savings.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`savings/list-category-coupons`](../models/savings/list-category-coupons.md) | When the user asks for coupons in a product category rather than a store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=savings%2Flist-category-coupons#inspect) |
| [`savings/list-hot-coupons`](../models/savings/list-hot-coupons.md) | For trending or today's best coupon codes without a specific store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=savings%2Flist-hot-coupons#inspect) |

## Quick start

[Preview `savings/list-category-coupons` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=savings%2Flist-category-coupons) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "savings/list-category-coupons", "category": "electronics"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
