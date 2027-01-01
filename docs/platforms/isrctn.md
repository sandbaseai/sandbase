# ISRCTN API: 1 endpoints with pricing and code examples

Call 1 ISRCTN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`isrctn/search`](../models/isrctn/search.md) | Find ISRCTN studies on a topic, from a sponsor or funder, in a country or with a recruitment status, before calling study for the full… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=isrctn%2Fsearch#inspect) |

## Quick start

[Preview `isrctn/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=isrctn%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "isrctn/search"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
