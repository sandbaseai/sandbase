# US Census Manufacturing API: pricing, parameters and code examples

`census/manufacturing` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Size a manufacturing industry by output: 'value of shipments and value added of plastics product manufacturing in Ohio', 'US semiconductor (334413) shipments 2024', 'manufacturing value added by county in Michigan…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves US manufacturing industry statistics including shipments, value added, payroll, worker hours, and material costs for NAICS sector 31-33 and its sub-industries. Data is sourced from either the Annual Integrated Economic Survey (AIES) for recent annual estimates or the Economic Census for 5-year benchmark counts. Requests can be filtered by manufacturing NAICS code, reference year, state, and county.

### Use cases

- Calculate total shipments and value added for the US semiconductor manufacturing industry (NAICS 334413).
- Compare production worker wages and total hours worked across different manufacturing sectors in Ohio.
- Evaluate end-of-year inventory and material costs for national manufacturing supply chains.
- Retrieve county-level value added figures across Michigan using the 2022 Economic Census dataset.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_query": "https://api.census.gov/data/2024/aiesbasic?get=group(AIES31BASIC01)&NAICS2017=31-33&SECTOR=31&ucgid=0100000US",
  "count": 1,
  "naics": {
    "code": "31-33",
    "label": "Manufacturing"
  },
  "observed_at_ms": 1797167746850,
  "records": [
    {
      "annual_payroll_usd_thousands": 890774936,
      "capital_expenditures_usd_thousands": null,
      "coefficients_of_variation_percent": {
        "annual_payroll_usd_thousands": 0.2,
        "cost_of_materials_usd_thousands": 0.1,
        "employees": 0.2,
        "end_of_year_inventories_usd_thousands": 0.2,
        "production_worker_hours_thousands": 0.2,
        "production_worker_wages_usd_thousands": 0.2,
        "production_workers": 0.2,
        "shipments_usd_thousands": 0.1,
        "value_added_usd_thousands": 0.1
      },
      "cost_of_materials_usd_thousands": 3809599065,
      "county_fips": null,
      "employees": 12010198,
      "end_of_year_inventories_usd_thousands": 957454646,
      "establishments": null,
      "flags": {},
      "geo_id": "0100000US",
      "level": "us",
      "naics": "31-33",
      "naics_label": "Manufacturing",
      "name": "United States",
      "production_worker_hours_thousands": 16664672,
      "production_worker_wages_usd_thousands": 526456901,
      "production_workers": 8428570,
      "shipments_usd_thousands": 6980505677,
      "state_fips": null,
      "value_added_usd_thousands": 3195429600
    }
  ],
  "retrieved_at": "2026-12-13T13:15:46Z",
  "source": "aies",
  "source_url": "https://data.census.gov/api/access/data/table?id=AIESBASIC2024.AIES31BASIC01&g=0100000US&naics=31-33",
  "table_id": "AIESBASIC2024.AIES31BASIC01",
  "year": 2024
}
```

### Response fields

| Field | Meaning |
|---|---|
| `source` | The query source program, either 'aies' for Annual Integrated Economic Survey or 'economic_census'. |
| `year` | The four-digit reference year for the reported statistics. |
| `naics.code` | The manufacturing NAICS code and label identifying the industry category. |
| `records[].shipments_usd_thousands` | Total value of industry shipments, reported in thousands of USD. |
| `records[].value_added_usd_thousands` | Total value added to materials in the manufacturing process, reported in thousands of USD. |
| `records[].annual_payroll_usd_thousands` | Total annual payroll across all manufacturing employees, in thousands of USD. |
| `records[].employees` | Total count of all employees in the specified industry and geography. |
| `records[].production_worker_hours_thousands` | Total number of production workers and the hours they worked in thousands of hours. |
| `records[].end_of_year_inventories_usd_thousands` | Value of all inventories on hand at the end of the reference year, reported in thousands of USD. |
| `records[].coefficients_of_variation_percent` | Statistical relative standard error percentages for individual metric estimates in AIES records. |

### Notes

- The 'source' defaults to 'aies' for reference years 2023 and later, but must switch to 'economic_census' for 2017 and 2022 or whenever requesting county-level breakdowns.
- Withheld data points or metrics not collected by a specific source (such as capital expenditures or establishment counts) return as null, with explanations provided in the 'flags' object.
- For monthly shipments, orders, and inventory data, use [census/m3](/apis/census/m3), or use [census/cbp](/apis/census/cbp) for local establishment and job counts.
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/manufacturing.json`](../../../catalog/models/census/manufacturing.json) · Store page: https://www.sandbase.ai/model/census/manufacturing
