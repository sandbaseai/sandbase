# US Census Popest Get API: pricing, parameters and code examples

`census/popest-get` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Fetch one county (Gallatin County 30 031) or one place (Billings city, place 06550) with every estimate year.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/popest-get", "file": "counties", "state": "06"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/popest-get', {'file': 'counties', 'state': '06'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/popest-get", {
  "file": "counties",
  "state": "06"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/popest-get", sandbase.Params{
	"file": "counties",
	"state": "06",
})
```

Same call via the path form: `POST /v1/api/census/popest-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `file` | string | yes | counties: counties/totals/co-est<YYYY>-alldata.csv (states and counties). subcounty: cities/totals/sub-est<YYYY>.csv (national, ~7.5 MB) or, with state, sub-est<YYYY>_<state>.csv.  |
| `place` | string |  | 5-digit place FIPS (subcounty). A number is zero-padded.  |
| `state` | string | yes | 2-digit state FIPS (30 = Montana). A number is zero-padded (6 -> "06").  |
| `concit` | string |  | 5-digit consolidated city FIPS (subcounty). A number is zero-padded.  |
| `county` | string |  | 3-digit county FIPS. A number is zero-padded.  |
| `cousub` | string |  | 5-digit county subdivision FIPS (subcounty; needs county). A number is zero-padded.  |
| `sumlev` | string |  | Summary level when the codes alone are ambiguous (e.g. 157 vs 162). A number is zero-padded (40 -> "040").  |
| `vintage` | string |  | Vintage year YYYY of the 2020-YYYY directory. Default: the newest directory listed under popest/datasets/. A numeric string is accepted.  |

## Details

This endpoint returns yearly population estimate records and demographic components of change for a single target geography from the US Census Population Estimates Program (PEP). Requests require selecting a dataset file type alongside identifying geographic codes such as state, county, place, county subdivision, or consolidated city FIPS codes. If multiple records match the supplied parameters, an explicit summary level code must also be provided.

### Use cases

- Retrieve complete historical population estimates across all available vintage years for a single county.
- Track annual components of population change, including net migration, births, and deaths, for a specific state.
- Fetch time-series population estimates for an incorporated city using its place FIPS code.
- Examine annual group quarters population shifts for a specified county subdivision.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/popest-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"file": "counties", "state": "06"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `concit` | string | No | 5-digit consolidated city FIPS (subcounty). A number is zero-padded. |
| `county` | string | No | 3-digit county FIPS. A number is zero-padded. |
| `cousub` | string | No | 5-digit county subdivision FIPS (subcounty; needs county). A number is zero-padded. |
| `file` | string | Yes | counties: counties/totals/co-est<YYYY>-alldata.csv (states and counties). subcounty: cities/totals/sub-est<YYYY>.csv (national, ~7.5 MB) or, with state, sub-est<YYYY>_<state>.csv. |
| `place` | string | No | 5-digit place FIPS (subcounty). A number is zero-padded. |
| `state` | string | Yes | 2-digit state FIPS (30 = Montana). A number is zero-padded (6 -> "06"). |
| `sumlev` | string | No | Summary level when the codes alone are ambiguous (e.g. 157 vs 162). A number is zero-padded (40 -> "040"). |
| `vintage` | string | No | Vintage year YYYY of the 2020-YYYY directory. Default: the newest directory listed under popest/datasets/. A numeric string is accepted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5",
  "count": 6,
  "file": "counties",
  "file_name": "co-est2025-alldata.csv",
  "file_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
  "geography": {
    "concit": null,
    "county": "000",
    "cousub": null,
    "geo_id": "06000",
    "name": "California",
    "place": null,
    "state": "06",
    "sumlev": "040"
  },
  "hash_source": "sha256:raw_file_bytes",
  "last_modified": "2026-03-26T12:15:28Z",
  "observed_at_ms": 1797167747158,
  "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
  "records": [
    {
      "births": 103116,
      "county": "000",
      "ctyname": "California",
      "deaths": 74350,
      "division": "9",
      "domesticmig": -62399,
      "estimates_base_2020": 39555703,
      "file": "counties",
      "geo_id": "06000",
      "gqestimates": 922058,
      "gqestimates_base_2020": 935458,
      "internationalmig": 1388,
      "naturalchg": 28766,
      "netmig": -61011,
      "npopchg": -27895,
      "popestimate": 39527808,
      "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
      "rbirth": null,
      "rdeath": null,
      "rdomesticmig": null,
      "region": "4",
      "residual": 4350,
      "retrieved_at": "2026-12-13T13:15:47Z",
      "rinternationalmig": null,
      "rnaturalchg": null,
      "rnetmig": null,
      "source_record_id": "v2025:counties:040:06000:2020",
      "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
      "state": "06",
      "stname": "California",
      "sumlev": "040",
      "vintage": 2025,
      "year": 2020
    }
  ],
  "retrieved_at": "2026-12-13T13:15:47Z",
  "size_bytes": 2071735,
  "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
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
| `count` | The total number of annual population estimate records returned for the geography. |
| `geography` | Metadata about the selected geography, including its standard name, FIPS components, and summary level. |
| `geography.geo_id` | The unique geographic identifier combining state and local FIPS codes, such as '06000'. |
| `geography.sumlev` | The three-digit summary level designating the geographic tier, such as '040' for a state. |
| `records[].year` | The reference calendar year for the annual demographic estimate record. |
| `records[].popestimate` | The total estimated resident population count for the given reference year. |
| `records[].naturalchg` | The net demographic change calculated as total births minus total deaths. |
| `records[].internationalmig` | The net international migration count into the geography during the estimate period. |
| `records[].domesticmig` | The net domestic migration count between this geography and other parts of the United States. |
| `years` | A list of all individual calendar years represented across the returned records. |

### Notes

- FIPS parameters such as state, county, place, cousub, concit, and sumlev can be passed as integers or strings and are automatically zero-padded to their standard lengths.
- If the provided codes map to more than one summary level, the API returns an invalid input error requiring the 'sumlev' parameter to disambiguate the request.
- To search or discover multiple geographies at once rather than fetching a single entity, use [census/popest-list](/apis/census/popest-list).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/popest-get.json`](../../../catalog/models/census/popest-get.json) · Store page: https://www.sandbase.ai/model/census/popest-get
