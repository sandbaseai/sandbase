# VA Loan Guaranty Hub API: 4 endpoints with pricing and code examples

Call 4 VA Loan Guaranty Hub endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lgy-va/condos-get-condo`](../models/lgy-va/condos-get-condo.md) | Retrieve the full status, address, and review dates for a specific VA condo record when you already have its numeric ID. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lgy-va%2Fcondos-get-condo#inspect) |
| [`lgy-va/condos-search-condos`](../models/lgy-va/condos-search-condos.md) | Find VA-approved or reviewed condominium developments in a US state or territory by name, city, county, or 6-character VA condo ID. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lgy-va%2Fcondos-search-condos#inspect) |
| [`lgy-va/loan-limits-county-loan-limits`](../models/lgy-va/loan-limits-county-loan-limits.md) | Check VA home loan guaranty limits for a US state or county. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=lgy-va%2Floan-limits-county-loan-limits#inspect) |
| [`lgy-va/stations-list-stations`](../models/lgy-va/stations-list-stations.md) | Look up VA Regional Loan Center station numbers to filter condo or builder searches. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=lgy-va%2Fstations-list-stations#inspect) |

## Quick start

[Preview `lgy-va/condos-get-condo` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lgy-va%2Fcondos-get-condo) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lgy-va/condos-get-condo", "id": 643383}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
