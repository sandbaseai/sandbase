# Ground Travel API: 1 endpoints with pricing and code examples

Call 1 Ground Travel endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ground-travel/search`](../models/ground-travel/search.md) | Search train and bus connections between European cities for a designated departure date. Returns scheduled operators, station locations,… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=ground-travel%2Fsearch#inspect) |

## Quick start

[Preview `ground-travel/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ground-travel%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ground-travel/search", "origin": "Berlin", "destination": "Prague", "date": "2027-01-26"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
