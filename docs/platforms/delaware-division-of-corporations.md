# Delaware Division of Corporations API: 3 endpoints with pricing and code examples

Call 3 Delaware Division of Corporations endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`delaware-corps/entity`](../models/delaware-corps/entity.md) | You have a Delaware file number (from `search` or a filing) and need the registration record and registered agent. | about $0.01 per call |
| [`delaware-corps/registered-agents`](../models/delaware-corps/registered-agents.md) | You need the contact details of a Delaware registered agent named on an entity record, or the full list of agents the Division posts. | about $0.01 per call |
| [`delaware-corps/search`](../models/delaware-corps/search.md) | You know an entity name or a Delaware file number and need the matching registrations and their file numbers; follow up with `entity` for… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "delaware-corps/entity", "file_number": "6872331"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
