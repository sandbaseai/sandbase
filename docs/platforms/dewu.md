# Dewu API: 1 endpoints with pricing and code examples

Call 1 Dewu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dewu/product-summary`](../models/dewu/product-summary.md) | Look up overall product price summaries for items on Dewu using an SPU identifier, product URL, or share link. | [$0.008334 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dewu%2Fproduct-summary#inspect) |

## Quick start

[Preview `dewu/product-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dewu%2Fproduct-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dewu/product-summary", "url": "1361813"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
