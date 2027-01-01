# Chicago Data Portal API: 6 endpoints with pricing and code examples

Call 6 Chicago Data Portal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-cityofchicago/dataset`](../models/data-cityofchicago/dataset.md) | Before `rows`: column field names and datatypes must come from here, not be guessed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofchicago%2Fdataset#inspect) |
| [`data-cityofchicago/datasets`](../models/data-cityofchicago/datasets.md) | Start here when the 4x4 dataset id is unknown: find the dataset, then call `dataset` for its columns and `rows` for its data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofchicago%2Fdatasets#inspect) |
| [`data-cityofchicago/facets`](../models/data-cityofchicago/facets.md) | Discover how the portal organises its assets before searching by category or tag. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofchicago%2Ffacets#inspect) |
| [`data-cityofchicago/row-count`](../models/data-cityofchicago/row-count.md) | Size a `rows` query before paging, or answer a pure how-many question. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofchicago%2Frow-count#inspect) |
| [`data-cityofchicago/rows`](../models/data-cityofchicago/rows.md) | Any question that needs actual records from a Chicago Data Portal dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofchicago%2Frows#inspect) |
| [`data-cityofchicago/service-requests`](../models/data-cityofchicago/service-requests.md) | Questions about Chicago 311 requests (potholes, graffiti, street lights, rodents, ...) by type, status, ward, area or time window, or one… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofchicago%2Fservice-requests#inspect) |

## Quick start

[Preview `data-cityofchicago/dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-cityofchicago%2Fdataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-cityofchicago/dataset", "dataset_id": "v6vf-nfxy"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
