# data.gov.au API: 3 endpoints with pricing and code examples

Call 3 data.gov.au endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-gov-au/get-dataset`](../models/data-gov-au/get-dataset.md) | After search_datasets, to read a dataset fully and pick a resource id for get_resource or query_datastore. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-gov-au%2Fget-dataset#inspect) |
| [`data-gov-au/list-organizations`](../models/data-gov-au/list-organizations.md) | Search Australian government organizations by query term. Retrieve organization slugs and metadata using limit, q, and cursor parameters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-gov-au%2Flist-organizations#inspect) |
| [`data-gov-au/search-datasets`](../models/data-gov-au/search-datasets.md) | Start here to find datasets and their resource ids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-gov-au%2Fsearch-datasets#inspect) |

## Quick start

[Preview `data-gov-au/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-gov-au%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-gov-au/get-dataset", "id": "nsw-population-projection"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
