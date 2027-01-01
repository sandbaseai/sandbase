# Baidu Hot Search API: 1 endpoints with pricing and code examples

Call 1 Baidu Hot Search endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`baidu-hot-search/trending`](../models/baidu-hot-search/trending.md) | Get real-time search rankings, heat scores, brief summaries, and URLs from Baidu trending boards based on the selected category. | [$0.015895 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=baidu-hot-search%2Ftrending#inspect) |

## Quick start

[Preview `baidu-hot-search/trending` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=baidu-hot-search%2Ftrending) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu-hot-search/trending"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
