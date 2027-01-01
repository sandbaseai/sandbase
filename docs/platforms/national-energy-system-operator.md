# National Energy System Operator API: 4 endpoints with pricing and code examples

Call 4 National Energy System Operator endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`neso-energy/get-dataset`](../models/neso-energy/get-dataset.md) | Inspecting a specific NESO dataset's description, tags, license, and resource IDs (needed for query_datastore). | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=neso-energy%2Fget-dataset#inspect) |
| [`neso-energy/list-organizations`](../models/neso-energy/list-organizations.md) | Discovering valid organization slugs and topic categories for search_datasets. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=neso-energy%2Flist-organizations#inspect) |
| [`neso-energy/query-datastore`](../models/neso-energy/query-datastore.md) | Fetching actual time-series rows (such as half-hourly demand forecasts or balancing metrics) from a resource whose datastore_active is true. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=neso-energy%2Fquery-datastore#inspect) |
| [`neso-energy/search-datasets`](../models/neso-energy/search-datasets.md) | Finding NESO Great Britain electricity demand forecasts, carbon intensity, balancing costs, ancillary services, or transmission datasets. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=neso-energy%2Fsearch-datasets#inspect) |

## Quick start

[Preview `neso-energy/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=neso-energy%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "neso-energy/get-dataset", "id": "8fbc8a09-06af-4c90-886f-d3025d38a349"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
