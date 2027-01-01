# City of Edmonton Open Data API: 8 endpoints with pricing and code examples

Call 8 City of Edmonton Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-edmonton-ca/building-permits`](../models/data-edmonton-ca/building-permits.md) | Permit activity at an address or in a neighbourhood, large commercial permits above a value, or permits issued in a period. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Fbuilding-permits#inspect) |
| [`data-edmonton-ca/business-licences`](../models/data-edmonton-ca/business-licences.md) | Is a business licensed in Edmonton, where, since when and until when; new licences in a category or neighbourhood. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Fbusiness-licences#inspect) |
| [`data-edmonton-ca/dataset`](../models/data-edmonton-ca/dataset.md) | Before `rows`: column field names and datatypes must come from here, not be guessed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Fdataset#inspect) |
| [`data-edmonton-ca/datasets`](../models/data-edmonton-ca/datasets.md) | Start here when the 4x4 dataset id is unknown: find the dataset, then call `dataset` for its columns and `rows` for its data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Fdatasets#inspect) |
| [`data-edmonton-ca/facets`](../models/data-edmonton-ca/facets.md) | Discover how the portal organises its assets before searching by category or tag. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Ffacets#inspect) |
| [`data-edmonton-ca/property`](../models/data-edmonton-ca/property.md) | Assessed value, zoning, lot size or year built of an Edmonton property by address or tax roll account; listing assessments on a street or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Fproperty#inspect) |
| [`data-edmonton-ca/row-count`](../models/data-edmonton-ca/row-count.md) | Size a `rows` query before paging, or answer a pure how-many question. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Frow-count#inspect) |
| [`data-edmonton-ca/rows`](../models/data-edmonton-ca/rows.md) | Any question that needs actual records from a Edmonton Open Data dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-edmonton-ca%2Frows#inspect) |

## Quick start

[Preview `data-edmonton-ca/building-permits` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-edmonton-ca%2Fbuilding-permits) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-edmonton-ca/building-permits"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
