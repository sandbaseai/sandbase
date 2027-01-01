# DataSF API: 8 endpoints with pricing and code examples

Call 8 DataSF endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-sf/building-permits-contractor-activity`](../models/data-sf/building-permits-contractor-activity.md) | Use to find the most active contractors in San Francisco, in one ZIP or for one kind of work; then pass a license_number to search_permits… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fbuilding-permits-contractor-activity#inspect) |
| [`data-sf/building-permits-get-permit`](../models/data-sf/building-permits-get-permit.md) | After search_permits, or when you have a San Francisco permit number, to read every published column of one permit and its contacts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fbuilding-permits-get-permit#inspect) |
| [`data-sf/building-permits-search-permits`](../models/data-sf/building-permits-search-permits.md) | Use for the permit history of a San Francisco address or parcel, a contractor's SF permits, new construction or demolitions in a period,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fbuilding-permits-search-permits#inspect) |
| [`data-sf/open-data-dataset`](../models/data-sf/open-data-dataset.md) | Before `rows`: column field names and datatypes must come from here, not be guessed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fopen-data-dataset#inspect) |
| [`data-sf/open-data-datasets`](../models/data-sf/open-data-datasets.md) | Start here when the 4x4 dataset id is unknown: find the dataset, then call `dataset` for its columns and `rows` for its data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fopen-data-datasets#inspect) |
| [`data-sf/open-data-facets`](../models/data-sf/open-data-facets.md) | Discover how the portal organises its assets before searching by category or tag. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fopen-data-facets#inspect) |
| [`data-sf/open-data-row-count`](../models/data-sf/open-data-row-count.md) | Size a `rows` query before paging, or answer a pure how-many question. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fopen-data-row-count#inspect) |
| [`data-sf/open-data-rows`](../models/data-sf/open-data-rows.md) | Any question that needs actual records from a DataSF dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sf%2Fopen-data-rows#inspect) |

## Quick start

[Preview `data-sf/building-permits-contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-sf%2Fbuilding-permits-contractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-sf/building-permits-contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
