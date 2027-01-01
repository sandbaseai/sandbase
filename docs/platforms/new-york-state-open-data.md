# New York State Open Data API: 3 endpoints with pricing and code examples

Call 3 New York State Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ny-gov/get-dataset`](../models/ny-gov/get-dataset.md) | Inspecting column field names, data types, attribution, and change timestamps before querying rows. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ny-gov%2Fget-dataset#inspect) |
| [`ny-gov/query-dataset`](../models/ny-gov/query-dataset.md) | Fetching structured tabular rows or aggregations from a known data.ny.gov dataset ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ny-gov%2Fquery-dataset#inspect) |
| [`ny-gov/search-datasets`](../models/ny-gov/search-datasets.md) | Finding New York State public datasets and their 4x4 Socrata identifiers. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ny-gov%2Fsearch-datasets#inspect) |

## Quick start

[Preview `ny-gov/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ny-gov%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ny-gov/get-dataset", "id": "kwxv-fwze"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
