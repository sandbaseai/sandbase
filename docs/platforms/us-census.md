# US Census API: 2 endpoints with pricing and code examples

Call 2 US Census endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`censusdata-xyz/explore-variables`](../models/censusdata-xyz/explore-variables.md) | Discover which US Census variables exist for a topic keyword. | [$0 per run](https://sandbaseai.github.io/cli/?model=censusdata-xyz%2Fexplore-variables#inspect) |
| [`censusdata-xyz/query`](../models/censusdata-xyz/query.md) | Ask any US Census question in plain English for a state, county, city, metro area, or ZIP code. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=censusdata-xyz%2Fquery#inspect) |

## Quick start

[Preview `censusdata-xyz/explore-variables` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=censusdata-xyz%2Fexplore-variables) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "censusdata-xyz/explore-variables", "keyword": "income"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
