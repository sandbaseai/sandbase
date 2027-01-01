# AeroDataBox API: 1 endpoints with pricing and code examples

Call 1 AeroDataBox endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aerodatabox/flights-search`](../models/aerodatabox/flights-search.md) | Find flight numbers that start with some characters, to confirm a number exists before asking for its status. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=aerodatabox%2Fflights-search#inspect) |

## Quick start

[Preview `aerodatabox/flights-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aerodatabox%2Fflights-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aerodatabox/flights-search", "q": "UA3"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
