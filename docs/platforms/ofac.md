# OFAC API: 8 endpoints with pricing and code examples

Call 8 OFAC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ofac/entity`](../models/ofac/entity.md) | You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record instead of the HTML… | about $0.01 per call |
| [`ofac/publications`](../models/ofac/publications.md) | Track when OFAC published list changes, or find the publication id of a change to fetch its delta. | about $0.01 per call |
| [`ofac/record`](../models/ofac/record.md) | You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool shows it. | about $0.01 per call |
| [`ofac/records-changes`](../models/ofac/records-changes.md) | Apply OFAC's own change history publication by publication instead of diffing snapshots. | about $0.01 per call |
| [`ofac/records-list`](../models/ofac/records-list.md) | Collect the whole SDN or Consolidated list record by record. | about $0.01 per call |
| [`ofac/reference-lists`](../models/ofac/reference-lists.md) | Before filtering by program, or to map a program code or list name seen in a record. | about $0.01 per call |
| [`ofac/search`](../models/ofac/search.md) | Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program / country / type, and… | about $0.01 per call |
| [`ofac/source-status`](../models/ofac/source-status.md) | Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the last run) and to… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/entity", "entity_id": "17250"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
