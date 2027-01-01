# Startpage API: 1 endpoints with pricing and code examples

Call 1 Startpage endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`startpage/search`](../models/startpage/search.md) | Search Startpage and retrieve organic web results, snippets, source URLs, and pagination details for a text query. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=startpage%2Fsearch#inspect) |

## Quick start

[Preview `startpage/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=startpage%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "startpage/search", "q": "Coffee"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
