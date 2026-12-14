# OpenSanctions API: 4 endpoints with pricing and code examples

Call 4 OpenSanctions endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`opensanctions/get-dataset`](../models/opensanctions/get-dataset.md) | With a dataset name from list_datasets, search facets or an entity's data sources. | about $0.01 per call |
| [`opensanctions/get-entity`](../models/opensanctions/get-entity.md) | After search_entities, with an entity_id. | about $0.01 per call |
| [`opensanctions/list-datasets`](../models/opensanctions/list-datasets.md) | To discover dataset names for search_entities (datasets / scope) and get_dataset. | about $0.01 per call |
| [`opensanctions/search-entities`](../models/opensanctions/search-entities.md) | Start here to find an entity_id for get_entity, or to browse a dataset or program with filters only (no q). | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opensanctions/get-dataset", "dataset": "us_ofac_sdn"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
