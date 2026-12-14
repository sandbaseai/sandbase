# US Census Saipe List API: pricing, parameters and code examples

`census/saipe-list` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full collection of county poverty counts/rates and median household income for a year, optionally for one state.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/saipe-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/saipe-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/saipe-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/saipe-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/census/saipe-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | SAIPE estimate year (directory saipe/datasets/<year>/<year>-state-and-county/). Default: the newest year directory. Positions verified against the 2019 and 2024 layout READMEs; lines that do not fit the layout are…  |
| `state` | string |  | State as 2-digit FIPS (30) or postal code (MT, mt). Pattern: ^([0-9]{2}\|[A-Za-z]{2})$.  |
| `page_size` | number |  | Records per page; default 500.  |
| `continuation` | string |  | Opaque cursor from the previous page's next_cursor. It pins the vintage, file, Last-Modified and size; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed)…  |

## Details

This API returns U.S. Census Bureau Small Area Income and Poverty Estimates (SAIPE) for national, state, and county geographies for a specified year. Results provide median household income along with poverty counts and percentages across several age brackets. Requests accept optional filters for estimate year, target state, and pagination cursor controls.

### Use cases

- Retrieve annual county-level poverty counts and median income across the entire United States.
- Filter income and child poverty statistics for all counties within a single target state.
- Track poverty distributions among school-age children (ages 5–17) for federal assistance qualification.
- Extract confidence intervals for median household income to evaluate local economic variation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/saipe-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's next_cursor. It pins the vintage, file, Last-Modified and size; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `page_size` | number | No | Records per page; default 500. |
| `state` | string | No | State as 2-digit FIPS (30) or postal code (MT, mt). Pattern: ^([0-9]{2}/[A-Za-z]{2})$. |
| `year` | number | No | SAIPE estimate year (directory saipe/datasets/<year>/<year>-state-and-county/). Default: the newest year directory. Positions verified against the 2019 and 2024 layout READMEs; lines that do not fit the layout are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "0a52f2bd461a08088b85f39cec698135e37920bd88f354a296e75df6128ffd79",
  "count": 500,
  "file_name": "est25all.txt",
  "file_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25all.txt",
  "has_more": true,
  "hash_source": "sha256:file_bytes",
  "last_modified": "2026-12-10T15:17:19Z",
  "next_cursor": "saipe1|2025|-|2026-12-10T15:17:19Z|846940|500",
  "observed_at_ms": 1797167748584,
  "offset": 0,
  "publication_id": "saipe2025:est25all.txt:2026-12-10T15:17:19Z",
  "records": [
    {
      "county_fips": "000",
      "file_tag": "est25all.txt 20NOV2026",
      "geo_id": "00000",
      "level": "us",
      "median_household_income": {
        "ci_lower": 84565,
        "ci_upper": 84995,
        "estimate": 84780
      },
      "name": "United States",
      "postal": "US",
      "poverty_age_0_17": {
        "ci_lower": 10331459,
        "ci_upper": 10636823,
        "estimate": 10484141,
        "percent": 14.8,
        "percent_ci_lower": 14.6,
        "percent_ci_upper": 15
      },
      "poverty_age_0_4": {
        "ci_lower": 2713283,
        "ci_upper": 2823245,
        "estimate": 2768264,
        "percent": 15.5,
        "percent_ci_lower": 15.2,
        "percent_ci_upper": 15.8
      },
      "poverty_all_ages": {
        "ci_lower": 38986818,
        "ci_upper": 39541548,
        "estimate": 39264183,
        "percent": 11.8,
        "percent_ci_lower": 11.7,
        "percent_ci_upper": 11.9
      },
      "poverty_related_children_5_17": {
        "ci_lower": 7334286,
        "ci_upper": 7562064,
        "estimate": 7448175,
        "percent": 14.2,
        "percent_ci_lower": 14,
        "percent_ci_upper": 14.4
      },
      "publication_id": "saipe2025:est25all.txt:2026-12-10T15:17:19Z",
      "retrieved_at": "2026-12-13T13:15:48Z",
      "source_record_id": "saipe2025:00000",
      "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25all.txt",
      "state_fips": "00",
      "year": 2025
    }
  ],
  "retrieved_at": "2026-12-13T13:15:48Z",
  "size_bytes": 846940,
  "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25all.txt",
  "state": null,
  "total_records": 3196,
  "year": 2025
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].geo_id` | The five-digit geographic identifier combining the two-digit state FIPS and three-digit county FIPS codes. |
| `records[].level` | The geographic hierarchy level of the record, such as us, state, or county. |
| `records[].median_household_income.estimate` | Estimated median household income in whole U.S. dollars. |
| `records[].median_household_income.ci_lower` | Lower bound of the 90-percent confidence interval for median household income in U.S. dollars. |
| `records[].poverty_all_ages.estimate` | Estimated total number of people of all ages living in poverty. |
| `records[].poverty_all_ages.percent` | Poverty rate for all ages expressed as a percentage. |
| `records[].poverty_age_0_4` | Poverty estimates and percentages for children under age 5, populated for national and state levels but null for county rows. |
| `records[].source_record_id` | Unique source identifier formatted as saipe<year>:<geo_id>. |
| `next_cursor` | Opaque continuation token pinning the file vintage, size, and offset for retrieving the next page. |

### Notes

- The state parameter accepts either a two-digit FIPS code (like '30') or a two-letter postal code (like 'MT').
- Pagination uses cursor-based tokens from next_cursor; if the underlying dataset updates between requests, passing a stale continuation cursor results in an invalid_input error.
- To look up targeted individual records rather than paging through full files, query [census/saipe-get](/apis/census/saipe-get).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/saipe-list.json`](../../../catalog/models/census/saipe-list.json) · Store page: https://www.sandbase.ai/model/census/saipe-list
