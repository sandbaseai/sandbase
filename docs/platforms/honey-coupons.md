# Honey coupons API: 3 endpoints with pricing and code examples

Call 3 Honey coupons endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`joinhoney/search-stores`](../models/joinhoney/search-stores.md) | Resolving a store name to the Honey label before store_coupons, or checking whether Honey covers a store. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=joinhoney%2Fsearch-stores#inspect) |
| [`joinhoney/stores-on-sale`](../models/joinhoney/stores-on-sale.md) | Discovering which stores have broad sales right now, then pulling details with store_coupons. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=joinhoney%2Fstores-on-sale#inspect) |
| [`joinhoney/top-stores`](../models/joinhoney/top-stores.md) | Which stores Honey members shop most right now, or a starting list of popular stores to pull coupons for. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=joinhoney%2Ftop-stores#inspect) |

## Quick start

[Preview `joinhoney/search-stores` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=joinhoney%2Fsearch-stores) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "joinhoney/search-stores", "query": "nike"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
