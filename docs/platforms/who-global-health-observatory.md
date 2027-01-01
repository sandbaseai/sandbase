# WHO Global Health Observatory API: 3 endpoints with pricing and code examples

Call 3 WHO Global Health Observatory endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`who-int/data`](../models/who-int/data.md) | Fetch one page of observations for a GHO indicator, filtered by spatial type (COUNTRY, REGION, WORLDBANKINCOMEGROUP, GLOBAL), ISO3/region… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=who-int%2Fdata#inspect) |
| [`who-int/dimensions`](../models/who-int/dimensions.md) | List the values of one GHO dimension (COUNTRY, REGION, WORLDBANKINCOMEGROUP, SEX, AGEGROUP, ...): code, title and parent (countries carry… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=who-int%2Fdimensions#inspect) |
| [`who-int/indicators`](../models/who-int/indicators.md) | Search the GHO indicator catalogue by words in the indicator name or code (case-insensitive substring; empty query lists everything). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=who-int%2Findicators#inspect) |

## Quick start

[Preview `who-int/data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=who-int%2Fdata) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "who-int/data", "indicator_code": "WHOSIS_000001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
