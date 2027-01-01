# O'Reilly Auto Parts API: 2 endpoints with pricing and code examples

Call 2 O'Reilly Auto Parts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`oreilly-auto-parts/product`](../models/oreilly-auto-parts/product.md) | Get specifications, retail pricing, localized stock availability, and promotional offers for an O'Reilly Auto Parts item using its product… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=oreilly-auto-parts%2Fproduct#inspect) |
| [`oreilly-auto-parts/search`](../models/oreilly-auto-parts/search.md) | Search O'Reilly Auto Parts catalog by keywords, vehicle identifiers, or part numbers to retrieve matching items, store availability, and… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=oreilly-auto-parts%2Fsearch#inspect) |

## Quick start

[Preview `oreilly-auto-parts/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=oreilly-auto-parts%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oreilly-auto-parts/product", "product_id": "BSG0-SC1001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
