# Virginia SCC API: 5 endpoints with pricing and code examples

Call 5 Virginia SCC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cis-scc-virginia/get-entity`](../models/cis-scc-virginia/get-entity.md) | After search_entities, to read the full record and current status of one entity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cis-scc-virginia%2Fget-entity#inspect) |
| [`cis-scc-virginia/get-entity-agent-history`](../models/cis-scc-virginia/get-entity-agent-history.md) | To see past and current registered agents of an entity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cis-scc-virginia%2Fget-entity-agent-history#inspect) |
| [`cis-scc-virginia/get-entity-filings`](../models/cis-scc-virginia/get-entity-filings.md) | To list an entity's filings and their document ids after search_entities or get_entity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cis-scc-virginia%2Fget-entity-filings#inspect) |
| [`cis-scc-virginia/get-entity-name-history`](../models/cis-scc-virginia/get-entity-name-history.md) | To see former and fictitious names of an entity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cis-scc-virginia%2Fget-entity-name-history#inspect) |
| [`cis-scc-virginia/search-entities`](../models/cis-scc-virginia/search-entities.md) | Start here to find an entity's business_id and SCC entity id; use get_entity for the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cis-scc-virginia%2Fsearch-entities#inspect) |

## Quick start

[Preview `cis-scc-virginia/get-entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cis-scc-virginia%2Fget-entity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cis-scc-virginia/get-entity", "business_id": "205321"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
