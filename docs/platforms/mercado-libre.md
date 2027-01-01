# Mercado Libre API: 1 endpoints with pricing and code examples

Call 1 Mercado Libre endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mercado-libre/search`](../models/mercado-libre/search.md) | Search Mercado Libre marketplace listings to retrieve organic product results, pricing details, seller names, ratings, and filter criteria. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=mercado-libre%2Fsearch#inspect) |

## Quick start

[Preview `mercado-libre/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mercado-libre%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mercado-libre/search", "q": "iphone"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
