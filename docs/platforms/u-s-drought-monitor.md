# U.S. Drought Monitor API: 1 endpoints with pricing and code examples

Call 1 U.S. Drought Monitor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`droughtmonitor-unl-edu/drought-map-dates`](../models/droughtmonitor-unl-edu/drought-map-dates.md) | Which map week is current, which weekly dates exist for history queries, national drought totals. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=droughtmonitor-unl-edu%2Fdrought-map-dates#inspect) |

## Quick start

[Preview `droughtmonitor-unl-edu/drought-map-dates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=droughtmonitor-unl-edu%2Fdrought-map-dates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "droughtmonitor-unl-edu/drought-map-dates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
