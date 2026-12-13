# US Census Manufacturing API: pricing, parameters and code examples

`census/manufacturing` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Size a manufacturing industry by output: 'value of shipments and value added of plastics product manufacturing in Ohio', 'US semiconductor (334413) shipments 2024', 'manufacturing value added by county in Michigan…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/manufacturing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/manufacturing', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/manufacturing", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/manufacturing", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/census/manufacturing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | Reference year: 2023 or later for aies, 2017 or 2022 for economic_census. Default: the newest published year of the source.  |
| `naics` | string |  | Manufacturing NAICS code: 31-33 (all manufacturing, the default), a subsector such as 326, down to a 6-digit industry such as 326199. Pattern: ^(31-33\|3[123][0-9]{1,4})$.  |
| `state` | string |  | State as postal code (OH) or 2-digit FIPS (39); * for every state; omit (or US) for the national total. Pattern: ^([0-9]{2}\|[A-Za-z]{2}\|\*)$.  |
| `county` | string |  | 3-digit county FIPS within the state (035 = Cuyahoga County, OH), or * for every county in the state. Needs state. Pattern: ^([0-9]{3}\|\*)$.  |
| `source` | string |  | Default aies, or economic_census when county is set or year is 2017/2022.  |

## Details

Manufacturing statistics for one NAICS industry (31-33 or any code under it): employees, production workers and hours, payroll and wages, value of shipments, value added, cost of materials, capital expenditures and end-of-year inventories, in thousands of dollars as published. source aies reads the Annual Integrated Economic Survey (AIES31BASIC01; reference years 2023+, US down to 6-digit NAICS, states down to 4-digit, with coefficients of variation); source economic_census reads the Economic Census (EC<yy>31BASIC; 2017 and 2022, US, states and counties, with establishment counts). Withheld cells are null with the flag explained.

### When to use

Size a manufacturing industry by output: 'value of shipments and value added of plastics product manufacturing in Ohio', 'US semiconductor (334413) shipments 2024', 'manufacturing value added by county in Michigan (2022 Economic Census)'. Use cbp for establishment and job counts by area, m3 for monthly shipments, orders and inventories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/manufacturing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `county` | string | No | 3-digit county FIPS within the state (035 = Cuyahoga County, OH), or * for every county in the state. Needs state. Pattern: ^([0-9]{3}/\*)$. |
| `naics` | string | No | Manufacturing NAICS code: 31-33 (all manufacturing, the default), a subsector such as 326, down to a 6-digit industry such as 326199. Pattern: ^(31-33/3[123][0-9]{1,4})$. |
| `source` | string | No | Default aies, or economic_census when county is set or year is 2017/2022. |
| `state` | string | No | State as postal code (OH) or 2-digit FIPS (39); * for every state; omit (or US) for the national total. Pattern: ^([0-9]{2}/[A-Za-z]{2}/\*)$. |
| `year` | number | No | Reference year: 2023 or later for aies, 2017 or 2022 for economic_census. Default: the newest published year of the source. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_query": "https://api.census.gov/data/2024/aiesbasic?get=group(AIES31BASIC01)&SECTOR=31&NAICS2017=326&ucgid=0400000US39",
  "count": 1,
  "naics": {
    "code": "326",
    "label": "Plastics and rubber products manufacturing"
  },
  "observed_at_ms": 1795303400926,
  "records": [
    {
      "annual_payroll_usd_thousands": 3721632,
      "capital_expenditures_usd_thousands": null,
      "coefficients_of_variation_percent": {
        "annual_payroll_usd_thousands": 3.1,
        "cost_of_materials_usd_thousands": 3.3,
        "employees": 3.2,
        "production_worker_hours_thousands": 3.3,
        "production_worker_wages_usd_thousands": 3.1,
        "production_workers": 3.3,
        "shipments_usd_thousands": 2.7,
        "value_added_usd_thousands": 2.7
      },
      "cost_of_materials_usd_thousands": 10628564,
      "county_fips": null,
      "employees": 60474,
      "end_of_year_inventories_usd_thousands": null,
      "establishments": null,
      "flags": {
        "end_of_year_inventories_usd_thousands": "N: not available or not comparable"
      },
      "geo_id": "0400000US39",
      "level": "state",
      "naics": "326",
      "naics_label": "Plastics and rubber products manufacturing",
      "name": "Ohio",
      "production_worker_hours_thousands": 90554,
      "production_worker_wages_usd_thousands": 2368227,
      "production_workers": 44900,
      "shipments_usd_thousands": 21152238,
      "state_fips": "39",
      "value_added_usd_thousands": 10681034
    }
  ],
  "retrieved_at": "2026-11-21T23:23:20Z",
  "source": "aies",
  "source_url": "https://data.census.gov/api/access/data/table?id=AIESBASIC2024.AIES31BASIC01&g=0400000US39&naics=326",
  "table_id": "AIESBASIC2024.AIES31BASIC01",
  "year": 2024
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/manufacturing.json`](../../../catalog/models/census/manufacturing.json) · Store page: https://www.sandbase.ai/model/census/manufacturing
