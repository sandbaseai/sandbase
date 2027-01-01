# Coupons.com API: 2 endpoints with pricing and code examples

Call 2 Coupons.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coupons/list-top-offers`](../models/coupons/list-top-offers.md) | Use for today's featured or best coupons across stores when no store is named. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coupons%2Flist-top-offers#inspect) |
| [`coupons/search-stores`](../models/coupons/search-stores.md) | Resolve a store name to the slug get_store_coupons takes, or check whether coupons.com covers a store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coupons%2Fsearch-stores#inspect) |

## Quick start

[Preview `coupons/list-top-offers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coupons%2Flist-top-offers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupons/list-top-offers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
