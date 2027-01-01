# Discount Tire API: 1 endpoints with pricing and code examples

Call 1 Discount Tire endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`discounttire/search`](../models/discounttire/search.md) | Find tires and prices at Discount Tire for a size or a brand or model; pass a result id to product for specs and all sizes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=discounttire%2Fsearch#inspect) |

## Quick start

[Preview `discounttire/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=discounttire%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discounttire/search", "query": "michelin defender"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
