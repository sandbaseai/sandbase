# US Census Bureau API: 12 endpoints with pricing and code examples

Call 12 US Census Bureau endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`census/cbp`](../models/census/cbp.md) | Count employers and jobs in an industry for an area: 'How many plastics manufacturers (NAICS 326) are in Ohio and what is their payroll?',… | about $0.01 per call |
| [`census/datasets`](../models/census/datasets.md) | Search the Census Data API catalog. | about $0.01 per call |
| [`census/geographies`](../models/census/geographies.md) | Geography resolver. | about $0.01 per call |
| [`census/m3`](../models/census/m3.md) | Latest factory orders or durable goods numbers and their trend: 'latest durable goods new orders and the monthly change' (category MDM),… | about $0.01 per call |
| [`census/manufacturing`](../models/census/manufacturing.md) | Size a manufacturing industry by output: 'value of shipments and value added of plastics product manufacturing in Ohio', 'US semiconductor… | about $0.01 per call |
| [`census/popest-get`](../models/census/popest-get.md) | Fetch one county (Gallatin County 30 031) or one place (Billings city, place 06550) with every estimate year. | about $0.01 per call |
| [`census/popest-list`](../models/census/popest-list.md) | Full collection of county or sub-county population estimates (annual population, births, deaths, migration) for a vintage, optionally for… | about $0.01 per call |
| [`census/popest-status`](../models/census/popest-status.md) | Before a collection run, to learn the current vintage and whether a PEP file changed since the last run. | about $0.01 per call |
| [`census/saipe-get`](../models/census/saipe-get.md) | Fetch one county's poverty and median household income estimates (Gallatin County: state 30, county 031). | about $0.01 per call |
| [`census/saipe-list`](../models/census/saipe-list.md) | Full collection of county poverty counts/rates and median household income for a year, optionally for one state. | about $0.01 per call |
| [`census/saipe-status`](../models/census/saipe-status.md) | Before a collection run, to learn the current SAIPE year and whether the files changed. | about $0.01 per call |
| [`census/variables`](../models/census/variables.md) | List variables of one dataset vintage. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/cbp", "naics": "326"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
