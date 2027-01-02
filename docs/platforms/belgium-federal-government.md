# Belgium Federal Government API: 3 endpoints with pricing and code examples

Call 3 Belgium Federal Government endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fgov-be/get-enterprise`](../models/fgov-be/get-enterprise.md) | Verifying a Belgian company's official legal name, active status, legal situation, start date, registered address, and contact details via… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fgov-be%2Fget-enterprise#inspect) |
| [`fgov-be/get-statistic-data`](../models/fgov-be/get-statistic-data.md) | Retrieving structured statistical table rows for a Belgian federal statistic discovered via search_statistics. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fgov-be%2Fget-statistic-data#inspect) |
| [`fgov-be/search-statistics`](../models/fgov-be/search-statistics.md) | Discovering Belgian federal statistical datasets (demographics, economy, VAT closures, bankruptcies, real estate) and their BeSTAT view IDs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fgov-be%2Fsearch-statistics#inspect) |

## Quick start

[Preview `fgov-be/get-enterprise` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fgov-be%2Fget-enterprise) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fgov-be/get-enterprise", "enterprise_number": "BE 0202239951"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
