# FDIC BankFind Suite API: 7 endpoints with pricing and code examples

Call 7 FDIC BankFind Suite endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`banks-data-fdic/deposits`](../models/banks-data-fdic/deposits.md) | Deposit market share: how much each bank holds in a city, county, state or MSA, or where one bank's deposits sit. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Fdeposits#inspect) |
| [`banks-data-fdic/failures`](../models/banks-data-fdic/failures.md) | Which banks failed in a period or state, who acquired them, how large they were and what they cost the Deposit Insurance Fund. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Ffailures#inspect) |
| [`banks-data-fdic/financials`](../models/banks-data-fdic/financials.md) | A bank's balance sheet, earnings, capital and asset quality over time, or every bank in one quarter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Ffinancials#inspect) |
| [`banks-data-fdic/history`](../models/banks-data-fdic/history.md) | What happened to a bank or its branches over time: when it opened, merged, changed its name or charter, or opened and closed branches. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Fhistory#inspect) |
| [`banks-data-fdic/institutions`](../models/banks-data-fdic/institutions.md) | Find a US bank or savings institution and its FDIC certificate number (CERT), which every other function filters on, or list banks by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Finstitutions#inspect) |
| [`banks-data-fdic/locations`](../models/banks-data-fdic/locations.md) | Where a bank has branches, or which banks have offices in a city, ZIP or state. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Flocations#inspect) |
| [`banks-data-fdic/summary`](../models/banks-data-fdic/summary.md) | State or national banking totals by year: how many banks a state had, total industry assets or deposits, net income, new charters or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banks-data-fdic%2Fsummary#inspect) |

## Quick start

[Preview `banks-data-fdic/deposits` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=banks-data-fdic%2Fdeposits) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "banks-data-fdic/deposits"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
