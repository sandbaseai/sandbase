# US Census Popest List API: pricing, parameters and code examples

`census/popest-list` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full collection of county or sub-county population estimates (annual population, births, deaths, migration) for a vintage, optionally for one state.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/popest-list", "file": "counties"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/popest-list', {'file': 'counties'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/popest-list", {
  "file": "counties"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/popest-list", sandbase.Params{
	"file": "counties",
})
```

Same call via the path form: `POST /v1/api/census/popest-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `file` | string | yes | counties: counties/totals/co-est<YYYY>-alldata.csv (states and counties). subcounty: cities/totals/sub-est<YYYY>.csv (national, ~7.5 MB) or, with state, sub-est<YYYY>_<state>.csv.  |
| `state` | string |  | Optional 2-digit state FIPS. counties: keeps that state's rows (state row included). subcounty: reads the per-state file sub-est<YYYY>_<n>.csv instead of the national file. Pattern: ^[0-9]{2}$.  |
| `sumlev` | string |  | Optional summary level filter (050 counties only, 162 incorporated places, 061 county subdivisions ...). Pattern: ^[0-9]{3}$.  |
| `vintage` | number |  | Vintage year YYYY of the 2020-YYYY directory. Default: the newest directory listed under popest/datasets/.  |
| `page_size` | number |  | Records (geography-years) per page; default 500.  |
| `continuation` | string |  | Opaque cursor from the previous page's next_cursor. It pins the vintage, file, Last-Modified and size; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed)…  |

## Details

The US Census Popest List API returns annual population estimates and demographic components of change from Census Population Estimates Program (PEP) files, broken down by individual geography and year. It requires specifying whether to load county-level or subcounty-level files, with optional filters for vintage year, summary level, and state FIPS code. Results are returned as a paginated list of geographic-year observations.

### Use cases

- Tracking annual population counts and net migration shifts across US counties for a specific vintage.
- Analyzing natural change by comparing birth and death counts and rates across states or county jurisdictions.
- Extracting multi-year municipal or subcounty population totals for a single state using its 2-digit FIPS code.
- Ingesting normalized Census PEP time-series records into data warehouses using stable record keys.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/popest-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"file": "counties"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's next_cursor. It pins the vintage, file, Last-Modified and size; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `file` | string | Yes | counties: counties/totals/co-est<YYYY>-alldata.csv (states and counties). subcounty: cities/totals/sub-est<YYYY>.csv (national, ~7.5 MB) or, with state, sub-est<YYYY>_<state>.csv. |
| `page_size` | number | No | Records (geography-years) per page; default 500. |
| `state` | string | No | Optional 2-digit state FIPS. counties: keeps that state's rows (state row included). subcounty: reads the per-state file sub-est<YYYY>_<n>.csv instead of the national file. Pattern: ^[0-9]{2}$. |
| `sumlev` | string | No | Optional summary level filter (050 counties only, 162 incorporated places, 061 county subdivisions ...). Pattern: ^[0-9]{3}$. |
| `vintage` | number | No | Vintage year YYYY of the 2020-YYYY directory. Default: the newest directory listed under popest/datasets/. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5",
  "count": 500,
  "file": "counties",
  "file_name": "co-est2025-alldata.csv",
  "file_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
  "has_more": true,
  "hash_source": "sha256:raw_file_bytes",
  "last_modified": "2026-03-26T12:15:28Z",
  "next_cursor": "pep1|2025|counties|-|-|2026-03-26T12:15:28Z|2071735|500",
  "observed_at_ms": 1797167747074,
  "offset": 0,
  "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
  "records": [
    {
      "births": 13899,
      "county": "000",
      "ctyname": "Alabama",
      "deaths": 15121,
      "division": "6",
      "domesticmig": 9450,
      "estimates_base_2020": 5025437,
      "file": "counties",
      "geo_id": "01000",
      "gqestimates": 132345,
      "gqestimates_base_2020": 129053,
      "internationalmig": 134,
      "naturalchg": -1222,
      "netmig": 9584,
      "npopchg": 7525,
      "popestimate": 5032962,
      "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
      "rbirth": null,
      "rdeath": null,
      "rdomesticmig": null,
      "region": "3",
      "residual": -837,
      "retrieved_at": "2026-12-13T13:15:47Z",
      "rinternationalmig": null,
      "rnaturalchg": null,
      "rnetmig": null,
      "source_record_id": "v2025:counties:040:01000:2020",
      "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
      "state": "01",
      "stname": "Alabama",
      "sumlev": "040",
      "vintage": 2025,
      "year": 2020
    }
  ],
  "retrieved_at": "2026-12-13T13:15:47Z",
  "size_bytes": 2071735,
  "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
  "state": null,
  "sumlev": null,
  "total_geographies": 3195,
  "total_records": 19170,
  "vintage": 2025,
  "vintage_directory": "2020-2025",
  "years": [
    2020
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_cursor` | An opaque pagination cursor string encoding vintage, file identifier, timestamp, size, and record offset for retrieving the next page. |
| `records[].geo_id` | The standard geographic identifier combining state and county FIPS codes (for example, '01000' for Alabama). |
| `records[].sumlev` | The 3-digit summary level code indicating geographic hierarchy, such as '040' for state-level totals or '050' for counties. |
| `records[].year` | The four-digit calendar year for the demographic estimate within the vintage series. |
| `records[].popestimate` | The total resident population estimate for the specified geography and year. |
| `records[].births` | The total number of live births recorded in that geography during the estimate period. |
| `records[].netmig` | The net number of migrants, combining both net domestic migration and net international migration. |
| `records[].rbirth` | The crude birth rate per 1,000 residents for the estimate year, or null when not calculated. |
| `records[].source_record_id` | The unique composite identifier structured as v<vintage>:<file>:<sumlev>:<geo_id>:<year>. |
| `total_records` | The total number of geography-year records available across the entire dataset matching the query. |

### Notes

- Pagination uses the continuation parameter; if the underlying data file updates between calls, requests fail with a publication_changed error rather than serving mixed versions.
- The file parameter accepts 'counties' (which includes states and counties with component rates) or 'subcounty' (which supplies population counts for cities, towns, and places).
- The optional state filter accepts a 2-digit FIPS string (pattern ^[0-9]{2}$) to restrict records to a specific state or load a dedicated per-state subcounty file.
- To look up metadata or monitor the availability of vintage publications, use [census/popest-status](/apis/census/popest-status).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/popest-list.json`](../../../catalog/models/census/popest-list.json) · Store page: https://www.sandbase.ai/model/census/popest-list
