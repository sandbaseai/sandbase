# Medicaid API: 5 endpoints with pricing and code examples

Call 5 Medicaid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-medicaid/drug-utilization-records-get`](../models/data-medicaid/drug-utilization-records-get.md) | Fetch or re-check a single row from a source_record_id produced by records_list. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-medicaid%2Fdrug-utilization-records-get#inspect) |
| [`data-medicaid/drug-utilization-records-list`](../models/data-medicaid/drug-utilization-records-list.md) | Collect the full current SDUD {year} or NADAC {year} table, or one state/quarter or one weekly as_of_date of it, page by page via… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-medicaid%2Fdrug-utilization-records-list#inspect) |
| [`data-medicaid/drug-utilization-source-status`](../models/data-medicaid/drug-utilization-source-status.md) | Before or between collections, to see whether SDUD {year} or NADAC {year} moved since the last snapshot, and to hand off the bulk file… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-medicaid%2Fdrug-utilization-source-status#inspect) |
| [`data-medicaid/prices-history`](../models/data-medicaid/prices-history.md) | Use with an NDC from `search` or from FDA's NDC directory for "how has the acquisition cost of Eliquis 5 mg changed since 2020". | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-medicaid%2Fprices-history#inspect) |
| [`data-medicaid/prices-search`](../models/data-medicaid/prices-search.md) | Start here for a price question about a drug: "what does a pharmacy salary for Eliquis 5 mg" or "which atorvastatin NDCs changed price… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-medicaid%2Fprices-search#inspect) |

## Quick start

[Preview `data-medicaid/drug-utilization-records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-medicaid%2Fdrug-utilization-records-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-medicaid/drug-utilization-records-get", "dataset": "sdud", "id": "FFSU|AK|00002143380|2025|4", "year": 2025}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
