# Diario Oficial de la Federacion API: 3 endpoints with pricing and code examples

Call 3 Diario Oficial de la Federacion endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dof-gob-mx/get-notice`](../models/dof-gob-mx/get-notice.md) | Reading the full official text of a Mexican federal decree, resolution, or agency notice identified from the DOF daily summary. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=dof-gob-mx%2Fget-notice#inspect) |
| [`dof-gob-mx/list-daily-summary`](../models/dof-gob-mx/list-daily-summary.md) | Tracking newly published Mexican federal decrees, resolutions, and agency notices in today's DOF edition. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dof-gob-mx%2Flist-daily-summary#inspect) |
| [`dof-gob-mx/list-indicators`](../models/dof-gob-mx/list-indicators.md) | Fetching official Mexican legal/tax exchange rates (DOLAR), inflation-indexed UDIS, and Banxico TIIE rates published in the DOF. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dof-gob-mx%2Flist-indicators#inspect) |

## Quick start

[Preview `dof-gob-mx/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dof-gob-mx%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dof-gob-mx/get-notice", "codigo": "5807401"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
