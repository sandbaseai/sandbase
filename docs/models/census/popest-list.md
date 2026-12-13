# US Census Popest List API: pricing, parameters and code examples

`census/popest-list` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full collection of county or sub-county population estimates (annual population, births, deaths, migration) for a vintage, optionally for one state.

## Pricing

- **$0.01 per call** (USD)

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

List Vintage 2020-YYYY population estimates from one PEP file as one record per geography and estimate year: counties (SUMLEV 040 states and 050 counties; components of change, group quarters and per-1,000 rates) or subcounty (places, county subdivisions, consolidated cities; population only). The whole file is fetched per call (2.1 MB counties, 7.5 MB national subcounty, ~30 KB per state) and paged from memory; the cursor pins vintage, file, Last-Modified and size and a changed file fails with publication_changed. source_record_id = v<vintage>:<file>:<sumlev>:<geo_id>:<year>. Names are decoded from Latin-1.

### When to use

Full collection of county or sub-county population estimates (annual population, births, deaths, migration) for a vintage, optionally for one state.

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

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/popest-list.json`](../../../catalog/models/census/popest-list.json) · Store page: https://www.sandbase.ai/model/census/popest-list
