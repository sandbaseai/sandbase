# US Census Cbp API: pricing, parameters and code examples

`census/cbp` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Count employers and jobs in an industry for an area: 'How many plastics manufacturers (NAICS 326) are in Ohio and what is their payroll?', 'employment in semiconductor manufacturing (334413) by state', 'manufacturing…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/cbp", "naics": "326"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/cbp', {'naics': '326'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/cbp", {
  "naics": "326"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/cbp", sandbase.Params{
	"naics": "326",
})
```

Same call via the path form: `POST /v1/api/census/cbp` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | Reference year. Default: the newest year data.census.gov posts (2023 as of November 2026; CBP appears about 18 months after the reference year).  |
| `naics` | string | yes | NAICS code at any level: 00 for all sectors, a sector such as 31-33 (manufacturing), 44-45 or 48-49, a subsector such as 326 (plastics and rubber products), down to a 6-digit industry such as 326199. NAICS 2017 codes…  |
| `state` | string |  | State as postal code (OH) or 2-digit FIPS (39); * for every state; omit (or US) for the national total. Pattern: ^([0-9]{2}\|[A-Za-z]{2}\|\*)$.  |
| `county` | string |  | 3-digit county FIPS within the state (035 = Cuyahoga County, OH), or * for every county in the state. Needs state. Pattern: ^([0-9]{3}\|\*)$.  |
| `by_size` | boolean |  | Also return each employment size class (<5 to 1,000+ employees). Default false.  |

## Details

Returns County Business Patterns (CBP) data covering establishment counts, March employment, and payroll for a specified NAICS industry. It accepts geographic filters down to the county level alongside reference years and employment size breakdowns. Withheld or noise-adjusted figures are parsed into structured values with explicit disclosure flags.

### Use cases

- Assess total manufacturing establishments and payroll across every county within a specific state.
- Compare employment and employer counts for semiconductor manufacturing across all 50 states.
- Analyze annual and first-quarter payroll changes in the plastics and rubber sector at the national level.
- Examine small business density by filtering employment size classes within a single county.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/cbp" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"naics": "326"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `by_size` | boolean | No | Also return each employment size class (<5 to 1,000+ employees). Default false. |
| `county` | string | No | 3-digit county FIPS within the state (035 = Cuyahoga County, OH), or * for every county in the state. Needs state. Pattern: ^([0-9]{3}/\*)$. |
| `naics` | string | Yes | NAICS code at any level: 00 for all sectors, a sector such as 31-33 (manufacturing), 44-45 or 48-49, a subsector such as 326 (plastics and rubber products), down to a 6-digit industry such as 326199. NAICS 2017 codes for 2017-2023, NAICS 2012 before. Pattern: ^(00/[0-9]{2}-[0-9]{2}/[0-9]{2,6})$. |
| `state` | string | No | State as postal code (OH) or 2-digit FIPS (39); * for every state; omit (or US) for the national total. Pattern: ^([0-9]{2}/[A-Za-z]{2}/\*)$. |
| `year` | number | No | Reference year. Default: the newest year data.census.gov posts (2023 as of November 2026; CBP appears about 18 months after the reference year). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_query": "https://api.census.gov/data/2023/cbp?get=group(CB2300CBP)&NAICS2017=326&ucgid=0100000US",
  "count": 1,
  "naics": {
    "code": "326",
    "label": "Plastics and rubber products manufacturing"
  },
  "observed_at_ms": 1797167745191,
  "records": [
    {
      "annual_payroll_usd_thousands": 49857914,
      "county_fips": null,
      "employees": 815991,
      "establishments": 11392,
      "first_quarter_payroll_usd_thousands": 12547388,
      "flags": {
        "annual_payroll_usd_thousands": "G: low noise: value changed by less than 2 percent",
        "employees": "G: low noise: value changed by less than 2 percent",
        "first_quarter_payroll_usd_thousands": "G: low noise: value changed by less than 2 percent"
      },
      "geo_id": "0100000US",
      "level": "us",
      "naics": "326",
      "naics_label": "Plastics and rubber products manufacturing",
      "name": "United States",
      "state_fips": null
    }
  ],
  "retrieved_at": "2026-12-13T13:15:45Z",
  "source_url": "https://data.census.gov/api/access/data/table?id=CBP2023.CB2300CBP&g=0100000US&naics=326",
  "table_id": "CBP2023.CB2300CBP",
  "year": 2023
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of geographic records returned in the response array. |
| `naics.code` | The queried NAICS industry code, ranging from 2-digit sectors to 6-digit detailed industries. |
| `naics.label` | The official descriptive title for the queried NAICS industry code. |
| `records[].annual_payroll_usd_thousands` | Total annual payroll for the area and industry in thousands of US dollars, or null if withheld for disclosure. |
| `records[].employees` | Total number of paid employees during the pay period including March 12, or null if withheld. |
| `records[].establishments` | Number of physical business locations operating in the specified industry and area. |
| `records[].first_quarter_payroll_usd_thousands` | Total payroll paid during the first quarter of the reference year in thousands of US dollars. |
| `records[].flags` | Object mapping data fields to explanatory status notes regarding data noise adjustments or disclosure withholding. |
| `records[].geo_id` | Census summary level geographic identifier (such as 0100000US for the entire nation). |
| `year` | The reference calendar year of the reported business data. |

### Notes

- To retrieve county-level data using a 3-digit county FIPS or '*', you must also supply the parent 'state' parameter.
- Data withheld to protect company confidentiality returns null values for numeric metrics alongside an explanation in 'records[].flags'.
- For industry output measures like shipments and value-added rather than basic employer counts, use [census/manufacturing](/apis/census/manufacturing).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/cbp.json`](../../../catalog/models/census/cbp.json) · Store page: https://www.sandbase.ai/model/census/cbp
