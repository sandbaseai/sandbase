# Utah Business Registration API: 5 endpoints with pricing and code examples

Call 5 Utah Business Registration endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`businessregistration-utah/check-name-availability`](../models/businessregistration-utah/check-name-availability.md) | Check whether a proposed Utah business name is already taken or close to an existing registration. | variable (reference: $0.01) |
| [`businessregistration-utah/get-entity`](../models/businessregistration-utah/get-entity.md) | You have a business_id (and reservation_id for a Name Reservation row) from search_entities and need the registration record, registered… | variable (reference: $0.01) |
| [`businessregistration-utah/get-filing-history`](../models/businessregistration-utah/get-filing-history.md) | You have a business_id from search_entities and need the chronological filings of the entity (formation, annual reports, amendments,… | variable (reference: $0.01) |
| [`businessregistration-utah/list-lookup-values`](../models/businessregistration-utah/list-lookup-values.md) | You need the entity_type key for a search_entities filter or want to know which statuses and status details the registry uses. | variable (reference: $0.01) |
| [`businessregistration-utah/search-entities`](../models/businessregistration-utah/search-entities.md) | Find Utah entities by name, entity number, principal or registered agent and get their business_id for the detail functions. | variable (reference: $0.01) |

## Quick start

[Preview `businessregistration-utah/check-name-availability` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=businessregistration-utah%2Fcheck-name-availability) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "businessregistration-utah/check-name-availability", "name": "Adobe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
