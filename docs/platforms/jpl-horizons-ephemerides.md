# JPL Horizons ephemerides API: 1 endpoints with pricing and code examples

Call 1 JPL Horizons ephemerides endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ssd-jpl-nasa/lookup-object`](../models/ssd-jpl-nasa/lookup-object.md) | First step when you have a name (Mars, Voyager, Apophis, Halley, JWST) and need the exact Horizons target ID for object_data or an… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ssd-jpl-nasa%2Flookup-object#inspect) |

## Quick start

[Preview `ssd-jpl-nasa/lookup-object` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ssd-jpl-nasa%2Flookup-object) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ssd-jpl-nasa/lookup-object", "query": "voyager"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
