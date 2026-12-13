# US Census Saipe List API: pricing, parameters and code examples

`census/saipe-list` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full collection of county poverty counts/rates and median household income for a year, optionally for one state.

## Pricing

- **$0.01 per call** (USD)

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

List SAIPE state-and-county poverty and median household income estimates for one year: est<yy>all.txt (US, 51 states, every county; 3,196 lines for 2024) or, with state, est<yy>-<st>.txt (state row first, then its counties). Fixed-width positions per the layout README: state 1-2, county 4-6, poverty all ages 8-48, age 0-17 50-90, related children 5-17 92-132, median household income 134-153, under 5 155-192 (US and states only), name 194-238, postal 240-241, file tag 243-264. Blanks and '.' become null; FIPS stay zero-padded strings. The file is fetched per call and paged from memory; the cursor pins year, file, Last-Modified and size. source_record_id = saipe<year>:<state_fips><county_fips>.

### When to use

Full collection of county poverty counts/rates and median household income for a year, optionally for one state.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "4860700c04e5b081bccdf8447b3239da65fbf3574404d3421f701ccd5021aff6",
  "count": 3,
  "file_name": "est24-mt.txt",
  "file_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24-mt.txt",
  "has_more": true,
  "hash_source": "sha256:file_bytes",
  "last_modified": "2026-01-27T15:47:47Z",
  "next_cursor": "saipe1|2024|MT|2026-01-27T15:47:47Z|15105|3",
  "observed_at_ms": 1792345628577,
  "offset": 0,
  "publication_id": "saipe2024:est24-mt.txt:2026-01-27T15:47:47Z",
  "records": [
    {
      "county_fips": "000",
      "file_tag": "est24-mt.txt 07JAN2026",
      "geo_id": "30000",
      "level": "state",
      "median_household_income": {
        "ci_lower": 73980,
        "ci_upper": 77060,
        "estimate": 75520
      },
      "name": "Montana",
      "postal": "MT",
      "poverty_age_0_17": {
        "ci_lower": 24048,
        "ci_upper": 29208,
        "estimate": 26628,
        "percent": 11.7,
        "percent_ci_lower": 10.6,
        "percent_ci_upper": 12.8
      },
      "poverty_age_0_4": {
        "ci_lower": 5998,
        "ci_upper": 7842,
        "estimate": 6920,
        "percent": 12.5,
        "percent_ci_lower": 10.8,
        "percent_ci_upper": 14.2
      },
      "poverty_all_ages": {
        "ci_lower": 110419,
        "ci_upper": 121789,
        "estimate": 116104,
        "percent": 10.4,
        "percent_ci_lower": 9.9,
        "percent_ci_upper": 10.9
      },
      "poverty_related_children_5_17": {
        "ci_lower": 16265,
        "ci_upper": 21001,
        "estimate": 18633,
        "percent": 10.9,
        "percent_ci_lower": 9.5,
        "percent_ci_upper": 12.3
      },
      "publication_id": "saipe2024:est24-mt.txt:2026-01-27T15:47:47Z",
      "retrieved_at": "2026-10-18T17:47:08Z",
      "source_record_id": "saipe2024:30000",
      "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24-mt.txt",
      "state_fips": "30",
      "year": 2024
    }
  ],
  "retrieved_at": "2026-10-18T17:47:08Z",
  "size_bytes": 15105,
  "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24-mt.txt",
  "state": "MT",
  "total_records": 57,
  "year": 2024
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/saipe-list.json`](../../../catalog/models/census/saipe-list.json) · Store page: https://www.sandbase.ai/model/census/saipe-list
