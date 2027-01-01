# Promocodes.com API: 2 endpoints with pricing and code examples

Call 2 Promocodes.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`promocodes/list-top-coupons`](../models/promocodes/list-top-coupons.md) | For trending or popular promo codes without a specific store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=promocodes%2Flist-top-coupons#inspect) |
| [`promocodes/search-stores`](../models/promocodes/search-stores.md) | To find the store slug for get_store_coupons when the user names a store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=promocodes%2Fsearch-stores#inspect) |

## Quick start

[Preview `promocodes/list-top-coupons` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=promocodes%2Flist-top-coupons) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "promocodes/list-top-coupons"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
