# Quince API: 2 endpoints with pricing and code examples

Call 2 Quince endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`quince/product`](../models/quince/product.md) | Check a Quince item's price, size or colour availability, materials or return policy, for a handle from `search` or a quince.com /… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quince%2Fproduct#inspect) |
| [`quince/search`](../models/quince/search.md) | Find Quince items by keyword (`cashmere sweater`, `gold hoop earrings`, `down jacket`) and pick a `handle` for `product`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quince%2Fsearch#inspect) |

## Quick start

[Preview `quince/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=quince%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quince/product", "handle": "women/cashmere/cashmere-crewneck-sweater"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
