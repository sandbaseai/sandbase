# StubHub API: 1 endpoints with pricing and code examples

Call 1 StubHub endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stubhub/search`](../models/stubhub/search.md) | Search public StubHub events by keywords such as an artist, team, venue or city. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=stubhub%2Fsearch#inspect) |

## Quick start

[Preview `stubhub/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stubhub%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stubhub/search", "query": "Lakers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
