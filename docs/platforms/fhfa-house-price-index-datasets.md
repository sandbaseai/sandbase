# FHFA House Price Index datasets API: 3 endpoints with pricing and code examples

Call 3 FHFA House Price Index datasets endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fhfa/records-get`](../models/fhfa/records-get.md) | Pull a single FHFA House Price Index record by dataset name and source record ID. Access index values, geography details, and period… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fhfa%2Frecords-get#inspect) |
| [`fhfa/records-list`](../models/fhfa/records-list.md) | To collect every index row of one dataset; iterate `next_cursor` until null. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fhfa%2Frecords-list#inspect) |
| [`fhfa/source-status`](../models/fhfa/source-status.md) | Before a collection run, to learn whether a dataset moved since the last snapshot, and to get the URL and size of files the downstream… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fhfa%2Fsource-status#inspect) |

## Quick start

[Preview `fhfa/records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fhfa%2Frecords-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fhfa/records-get", "dataset": "master", "source_record_id": "traditional|purchase-only|quarterly|CA|2026|2"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
