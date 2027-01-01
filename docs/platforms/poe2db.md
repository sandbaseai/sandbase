# PoE2DB API: 3 endpoints with pricing and code examples

Call 3 PoE2DB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`poe2db-tw/get-entity`](../models/poe2db-tw/get-entity.md) | Use when you have a PoE2DB slug (from search_database) or a poe2db.tw/us/... | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=poe2db-tw%2Fget-entity#inspect) |
| [`poe2db-tw/list-patch-notes`](../models/poe2db-tw/list-patch-notes.md) | Use to discover PoE2DB patch note version pages and obtain their slugs for get_entity. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=poe2db-tw%2Flist-patch-notes#inspect) |
| [`poe2db-tw/search-database`](../models/poe2db-tw/search-database.md) | Start here to find a Path of Exile 2 gem, unique item, passive, or wiki page slug for get_entity. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=poe2db-tw%2Fsearch-database#inspect) |

## Quick start

[Preview `poe2db-tw/get-entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=poe2db-tw%2Fget-entity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "poe2db-tw/get-entity", "slug": "Fireball"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
