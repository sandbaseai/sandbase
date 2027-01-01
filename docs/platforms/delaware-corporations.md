# Delaware Corporations API: 3 endpoints with pricing and code examples

Call 3 Delaware Corporations endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`delaware-corps/entity`](../models/delaware-corps/entity.md) | You have a Delaware file number (from `search` or a filing) and need the registration record and registered agent. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=delaware-corps%2Fentity#inspect) |
| [`delaware-corps/registered-agents`](../models/delaware-corps/registered-agents.md) | You need the contact details of a Delaware registered agent named on an entity record, or the full list of agents the Division posts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=delaware-corps%2Fregistered-agents#inspect) |
| [`delaware-corps/search`](../models/delaware-corps/search.md) | You know an entity name or a Delaware file number and need the matching registrations and their file numbers; follow up with `entity` for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=delaware-corps%2Fsearch#inspect) |

## Quick start

[Preview `delaware-corps/entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=delaware-corps%2Fentity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "delaware-corps/entity", "file_number": "6872331"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
