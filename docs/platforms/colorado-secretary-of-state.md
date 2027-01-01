# Colorado Secretary of State API: 3 endpoints with pricing and code examples

Call 3 Colorado Secretary of State endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sos-state-co-us/entity`](../models/sos-state-co-us/entity.md) | You have an entity_id from `search` (or a Colorado SOS ID number) and need the current record. | [variable (reference: $0.006)](https://sandbaseai.github.io/cli/?model=sos-state-co-us%2Fentity#inspect) |
| [`sos-state-co-us/filings`](../models/sos-state-co-us/filings.md) | You need due dates, filed documents or the event timeline for an entity_id from `search` or `entity`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-state-co-us%2Ffilings#inspect) |
| [`sos-state-co-us/search`](../models/sos-state-co-us/search.md) | Start here to find the 11-digit entity_id for `entity` and `filings`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-state-co-us%2Fsearch#inspect) |

## Quick start

[Preview `sos-state-co-us/entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sos-state-co-us%2Fentity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sos-state-co-us/entity", "entity_id": "20201707433"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
