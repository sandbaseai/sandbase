# NASA POWER API: 1 endpoints with pricing and code examples

Call 1 NASA POWER endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`power-larc-nasa/list-parameters`](../models/power-larc-nasa/list-parameters.md) | Find the code for a quantity (soil wetness, dew point, growing degree days) before asking for its history. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=power-larc-nasa%2Flist-parameters#inspect) |

## Quick start

[Preview `power-larc-nasa/list-parameters` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=power-larc-nasa%2Flist-parameters) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "power-larc-nasa/list-parameters"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
