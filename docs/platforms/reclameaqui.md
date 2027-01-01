# ReclameAQUI API: 1 endpoints with pricing and code examples

Call 1 ReclameAQUI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`reclameaqui/search`](../models/reclameaqui/search.md) | Search ReclameAQUI for Brazilian company profiles and customer complaints using keywords, company names, or identifiers. Retrieve customer… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=reclameaqui%2Fsearch#inspect) |

## Quick start

[Preview `reclameaqui/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=reclameaqui%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclameaqui/search", "q": "assistcard"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
