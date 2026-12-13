# US Census Cbp API: pricing, parameters and code examples

`census/cbp` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Count employers and jobs in an industry for an area: 'How many plastics manufacturers (NAICS 326) are in Ohio and what is their payroll?', 'employment in semiconductor manufacturing (334413) by state', 'manufacturing…

## Pricing

- **$0.01 per call** (USD)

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

County Business Patterns for one NAICS industry: establishments, March employment and annual and first-quarter payroll for the nation, a state, every state, a county or every county in a state, as labeled records with disclosure and noise flags resolved (withheld cells are null with the flag explained). Reads the CBP table (CBP<year>.CB<yy>00CBP) from the keyless data.census.gov backend; NAICS levels from 2-digit sectors to 6-digit industries.

### When to use

Count employers and jobs in an industry for an area: 'How many plastics manufacturers (NAICS 326) are in Ohio and what is their payroll?', 'employment in semiconductor manufacturing (334413) by state', 'manufacturing (31-33) establishments by county in Ohio'. For output measures (shipments, value added) use manufacturing; for any other CBP column use data.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_query": "https://api.census.gov/data/2023/cbp?get=group(CB2300CBP)&NAICS2017=326&ucgid=0400000US39",
  "count": 1,
  "naics": {
    "code": "326",
    "label": "Plastics and rubber products manufacturing"
  },
  "observed_at_ms": 1795303400635,
  "records": [
    {
      "annual_payroll_usd_thousands": 4096291,
      "county_fips": null,
      "employees": 67100,
      "establishments": 827,
      "first_quarter_payroll_usd_thousands": 1036089,
      "flags": {
        "annual_payroll_usd_thousands": "G: low noise: value changed by less than 2 percent",
        "employees": "G: low noise: value changed by less than 2 percent",
        "first_quarter_payroll_usd_thousands": "G: low noise: value changed by less than 2 percent"
      },
      "geo_id": "0400000US39",
      "level": "state",
      "naics": "326",
      "naics_label": "Plastics and rubber products manufacturing",
      "name": "Ohio",
      "state_fips": "39"
    }
  ],
  "retrieved_at": "2026-11-21T23:23:20Z",
  "source_url": "https://data.census.gov/api/access/data/table?id=CBP2023.CB2300CBP&g=0400000US39&naics=326",
  "table_id": "CBP2023.CB2300CBP",
  "year": 2023
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/cbp.json`](../../../catalog/models/census/cbp.json) · Store page: https://www.sandbase.ai/model/census/cbp
