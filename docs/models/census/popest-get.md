# US Census Popest Get API: pricing, parameters and code examples

`census/popest-get` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Fetch one county (Gallatin County 30 031) or one place (Billings city, place 06550) with every estimate year.

## Pricing

- **$0.01 per call** (USD)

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

One PEP geography by its own codes, as its estimate-year records (same shape as popest_list). counties: state + county (county omitted or 000 = the state row). subcounty: the per-state file; select by place (default SUMLEV 162, or 157 together with county), cousub + county (SUMLEV 061), concit, or an explicit sumlev; nothing but state = the state row. More than one matching row is invalid_input asking for sumlev; none is not_found. state, county, place, cousub, concit and sumlev may be numbers (6 becomes 06, 40 becomes 040). Unknown options are rejected by name.

### When to use

Fetch one county (Gallatin County 30 031) or one place (Billings city, place 06550) with every estimate year.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5",
  "count": 6,
  "file": "counties",
  "file_name": "co-est2025-alldata.csv",
  "file_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
  "geography": {
    "concit": null,
    "county": "031",
    "cousub": null,
    "geo_id": "30031",
    "name": "Gallatin County",
    "place": null,
    "state": "30",
    "sumlev": "050"
  },
  "hash_source": "sha256:raw_file_bytes",
  "last_modified": "2026-03-26T12:15:28Z",
  "observed_at_ms": 1792345644519,
  "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
  "records": [
    {
      "births": 290,
      "county": "031",
      "ctyname": "Gallatin County",
      "deaths": 133,
      "division": "8",
      "domesticmig": 489,
      "estimates_base_2020": 118957,
      "file": "counties",
      "geo_id": "30031",
      "gqestimates": 4148,
      "gqestimates_base_2020": 4158,
      "internationalmig": 7,
      "naturalchg": 157,
      "netmig": 496,
      "npopchg": 636,
      "popestimate": 119593,
      "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
      "rbirth": null,
      "rdeath": null,
      "rdomesticmig": null,
      "region": "4",
      "residual": -17,
      "retrieved_at": "2026-10-18T17:47:24Z",
      "rinternationalmig": null,
      "rnaturalchg": null,
      "rnetmig": null,
      "source_record_id": "v2025:counties:050:30031:2020",
      "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
      "state": "30",
      "stname": "Montana",
      "sumlev": "050",
      "vintage": 2025,
      "year": 2020
    }
  ],
  "retrieved_at": "2026-10-18T17:47:24Z",
  "size_bytes": 2071735,
  "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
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
Machine-readable: [`catalog/models/census/popest-get.json`](../../../catalog/models/census/popest-get.json) · Store page: https://www.sandbase.ai/model/census/popest-get
