# Kleinanzeigen API: 1 endpoints with pricing and code examples

Call 1 Kleinanzeigen endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kleinanzeigen/search`](../models/kleinanzeigen/search.md) | Search classified advertisements on Kleinanzeigen using keywords, categories, locations, and price ranges. Returns listing details… | [$0.012687 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=kleinanzeigen%2Fsearch#inspect) |

## Quick start

[Preview `kleinanzeigen/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kleinanzeigen%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kleinanzeigen/search"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
