# US Census Bureau API: 12 endpoints with pricing and code examples

Call 12 US Census Bureau endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`census/cbp`](../models/census/cbp.md) | Count employers and jobs in an industry for an area: 'How many plastics manufacturers (NAICS 326) are in Ohio and what is their payroll?',… | variable (reference: $0.01) |
| [`census/datasets`](../models/census/datasets.md) | Search the Census Data API catalog. | variable (reference: $0.01) |
| [`census/geographies`](../models/census/geographies.md) | Geography resolver. | variable (reference: $0.01) |
| [`census/m3`](../models/census/m3.md) | Latest factory orders or durable goods numbers and their trend: 'latest durable goods new orders and the monthly change' (category MDM),… | variable (reference: $0.01) |
| [`census/manufacturing`](../models/census/manufacturing.md) | Size a manufacturing industry by output: 'value of shipments and value added of plastics product manufacturing in Ohio', 'US semiconductor… | variable (reference: $0.01) |
| [`census/popest-get`](../models/census/popest-get.md) | Fetch one county (Gallatin County 30 031) or one place (Billings city, place 06550) with every estimate year. | variable (reference: $0.01) |
| [`census/popest-list`](../models/census/popest-list.md) | Full collection of county or sub-county population estimates (annual population, births, deaths, migration) for a vintage, optionally for… | variable (reference: $0.01) |
| [`census/popest-status`](../models/census/popest-status.md) | Before a collection run, to learn the current vintage and whether a PEP file changed since the last run. | variable (reference: $0.01) |
| [`census/saipe-get`](../models/census/saipe-get.md) | Fetch one county's poverty and median household income estimates (Gallatin County: state 30, county 031). | variable (reference: $0.01) |
| [`census/saipe-list`](../models/census/saipe-list.md) | Full collection of county poverty counts/rates and median household income for a year, optionally for one state. | variable (reference: $0.01) |
| [`census/saipe-status`](../models/census/saipe-status.md) | Before a collection run, to learn the current SAIPE year and whether the files changed. | variable (reference: $0.01) |
| [`census/variables`](../models/census/variables.md) | List variables of one dataset vintage. | variable (reference: $0.01) |

## Quick start

[Preview `census/cbp` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=census%2Fcbp) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/cbp", "naics": "326"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
