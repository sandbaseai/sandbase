# Socrata API: 3 endpoints with pricing and code examples

Call 3 Socrata endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`socrata/describe-dataset`](../models/socrata/describe-dataset.md) | Before query_dataset, to learn the exact field names and types for select/where/order, and to size a dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=socrata%2Fdescribe-dataset#inspect) |
| [`socrata/query-dataset`](../models/socrata/query-dataset.md) | Any question that needs actual records or aggregates from an open-data dataset (permit lookups by address or number, inspection results,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=socrata%2Fquery-dataset#inspect) |
| [`socrata/search-datasets`](../models/socrata/search-datasets.md) | Start here for city, county or state open data (permits, inspections, 311, code violations, business licenses, crime, property) when the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=socrata%2Fsearch-datasets#inspect) |

## Quick start

[Preview `socrata/describe-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=socrata%2Fdescribe-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "socrata/describe-dataset", "dataset_id": "ydr8-5enu", "portal": "https://data.cityofchicago.org"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
