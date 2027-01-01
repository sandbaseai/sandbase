# Missouri Secretary of State API: 3 endpoints with pricing and code examples

Call 3 Missouri Secretary of State endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bsd-sos-mo/get-entity`](../models/bsd-sos-mo/get-entity.md) | You have a business_entity_id from search_entities or get_registered_agent and need the full registration record, filing history or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bsd-sos-mo%2Fget-entity#inspect) |
| [`bsd-sos-mo/get-registered-agent`](../models/bsd-sos-mo/get-registered-agent.md) | You have a reg_agent_id from search_entities or get_entity and need the agent's address or the list of entities it represents. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bsd-sos-mo%2Fget-registered-agent#inspect) |
| [`bsd-sos-mo/search-entities`](../models/bsd-sos-mo/search-entities.md) | You know (part of) a Missouri business name or a charter number (LC1041362, LP0013885, FL001415560, 00123456 ...) and need the entity's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bsd-sos-mo%2Fsearch-entities#inspect) |

## Quick start

[Preview `bsd-sos-mo/get-entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bsd-sos-mo%2Fget-entity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bsd-sos-mo/get-entity", "business_entity_id": "2945014"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
