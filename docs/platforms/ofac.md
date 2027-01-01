# OFAC API: 8 endpoints with pricing and code examples

Call 8 OFAC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ofac/entity`](../models/ofac/entity.md) | You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record instead of the HTML… | variable (reference: $0.01) |
| [`ofac/publications`](../models/ofac/publications.md) | Track when OFAC published list changes, or find the publication id of a change to fetch its delta. | variable (reference: $0.01) |
| [`ofac/record`](../models/ofac/record.md) | You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool shows it. | variable (reference: $0.01) |
| [`ofac/records-changes`](../models/ofac/records-changes.md) | Apply OFAC's own change history publication by publication instead of diffing snapshots. | variable (reference: $0.01) |
| [`ofac/records-list`](../models/ofac/records-list.md) | Collect the whole SDN or Consolidated list record by record. | variable (reference: $0.01) |
| [`ofac/reference-lists`](../models/ofac/reference-lists.md) | Before filtering by program, or to map a program code or list name seen in a record. | variable (reference: $0.01) |
| [`ofac/search`](../models/ofac/search.md) | Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program / country / type, and… | variable (reference: $0.01) |
| [`ofac/source-status`](../models/ofac/source-status.md) | Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the last run) and to… | variable (reference: $0.01) |

## Quick start

[Preview `ofac/entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ofac%2Fentity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/entity", "entity_id": "17250"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
