# OpenSanctions API: 4 endpoints with pricing and code examples

Call 4 OpenSanctions endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`opensanctions/get-dataset`](../models/opensanctions/get-dataset.md) | With a dataset name from list_datasets, search facets or an entity's data sources. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opensanctions%2Fget-dataset#inspect) |
| [`opensanctions/get-entity`](../models/opensanctions/get-entity.md) | After search_entities, with an entity_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opensanctions%2Fget-entity#inspect) |
| [`opensanctions/list-datasets`](../models/opensanctions/list-datasets.md) | To discover dataset names for search_entities (datasets / scope) and get_dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opensanctions%2Flist-datasets#inspect) |
| [`opensanctions/search-entities`](../models/opensanctions/search-entities.md) | Start here to find an entity_id for get_entity, or to browse a dataset or program with filters only (no q). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opensanctions%2Fsearch-entities#inspect) |

## Quick start

[Preview `opensanctions/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=opensanctions%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opensanctions/get-dataset", "dataset": "us_ofac_sdn"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
