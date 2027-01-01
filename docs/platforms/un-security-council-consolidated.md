# UN Security Council Consolidated API: 4 endpoints with pricing and code examples

Call 4 UN Security Council Consolidated endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`scsanctions-un/records-get`](../models/scsanctions-un/records-get.md) | Look up one UN-listed party by its UN reference number (the key shared with EU, UK and Japan records of UN-derived listings) or DATAID. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=scsanctions-un%2Frecords-get#inspect) |
| [`scsanctions-un/records-list`](../models/scsanctions-un/records-list.md) | Collect the whole UN consolidated list, or all records of one regime / type, as a snapshot tied to one publication. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=scsanctions-un%2Frecords-list#inspect) |
| [`scsanctions-un/search`](../models/scsanctions-un/search.md) | Screen a name against the UN Security Council Consolidated List and get reference numbers for records_get. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=scsanctions-un%2Fsearch#inspect) |
| [`scsanctions-un/source-status`](../models/scsanctions-un/source-status.md) | Decide whether a new snapshot of the UN list is worth collecting, or get the publication_id to compare with a cursor or a previous… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=scsanctions-un%2Fsource-status#inspect) |

## Quick start

[Preview `scsanctions-un/records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=scsanctions-un%2Frecords-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scsanctions-un/records-get", "reference_number": "QDi.001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
