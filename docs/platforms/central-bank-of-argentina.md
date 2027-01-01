# Central Bank of Argentina API: 4 endpoints with pricing and code examples

Call 4 Central Bank of Argentina endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bcra-gob-ar/get-exchange-rates`](../models/bcra-gob-ar/get-exchange-rates.md) | Checking official Argentine Peso (ARS) exchange rates and cross rates published by BCRA for one or all currencies on a given date. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bcra-gob-ar%2Fget-exchange-rates#inspect) |
| [`bcra-gob-ar/get-variable-series`](../models/bcra-gob-ar/get-variable-series.md) | Get historical time-series data for Central Bank of Argentina monetary indicators by variable ID, with optional date range filters and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bcra-gob-ar%2Fget-variable-series#inspect) |
| [`bcra-gob-ar/list-financial-entities`](../models/bcra-gob-ar/list-financial-entities.md) | Looking up official BCRA bank codes and institution names in Argentina. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bcra-gob-ar%2Flist-financial-entities#inspect) |
| [`bcra-gob-ar/list-variables`](../models/bcra-gob-ar/list-variables.md) | Finding BCRA variable IDs (such as 1 for international reserves, 4 for retail USD/ARS, 5 for wholesale USD/ARS, 7 for BADLAR) and checking… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bcra-gob-ar%2Flist-variables#inspect) |

## Quick start

[Preview `bcra-gob-ar/get-exchange-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bcra-gob-ar%2Fget-exchange-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bcra-gob-ar/get-exchange-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
