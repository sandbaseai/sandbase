# HUD USER Fair Market API: 3 endpoints with pricing and code examples

Call 3 HUD USER Fair Market endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`huduser/records-get`](../models/huduser/records-get.md) | Look up one county, town or ZIP; also accepts a full source_record_id such as fmr:2027:0100199999. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huduser%2Frecords-get#inspect) |
| [`huduser/records-list`](../models/huduser/records-list.md) | Bulk collection of FMRs, Small Area FMRs, FMR history or income limits. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huduser%2Frecords-list#inspect) |
| [`huduser/source-status`](../models/huduser/source-status.md) | Before or between records_list runs, to see whether the publication moved; to get the file URL and size as a hand-off. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huduser%2Fsource-status#inspect) |

## Quick start

[Preview `huduser/records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=huduser%2Frecords-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huduser/records-get", "dataset": "fmr", "id": "0100199999"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
