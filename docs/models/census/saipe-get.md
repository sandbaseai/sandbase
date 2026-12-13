# US Census Saipe Get API: pricing, parameters and code examples

`census/saipe-get` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Fetch one county's poverty and median household income estimates (Gallatin County: state 30, county 031).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/saipe-get", "state": "06"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/saipe-get', {'state': '06'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/saipe-get", {
  "state": "06"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/saipe-get", sandbase.Params{
	"state": "06",
})
```

Same call via the path form: `POST /v1/api/census/saipe-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | SAIPE estimate year (directory saipe/datasets/<year>/<year>-state-and-county/). Default: the newest year directory. Positions verified against the 2019 and 2024 layout READMEs; lines that do not fit the layout are…  |
| `state` | string | yes | State as 2-digit FIPS (30) or postal code (MT); 00 or US for the national row. Pattern: ^([0-9]{2}\|[A-Za-z]{2})$.  |
| `county` | string |  | 3-digit county FIPS; omitted or 000 = the state row. Pattern: ^[0-9]{3}$.  |

## Details

One SAIPE record by state and county FIPS for a year: reads est<yy>-<st>.txt (county omitted or 000 = the state row) or, for state 00 / US, the national row of est<yy>us.txt. Same record shape as saipe_list.

### When to use

Fetch one county's poverty and median household income estimates (Gallatin County: state 30, county 031).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/saipe-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state": "06"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `county` | string | No | 3-digit county FIPS; omitted or 000 = the state row. Pattern: ^[0-9]{3}$. |
| `state` | string | Yes | State as 2-digit FIPS (30) or postal code (MT); 00 or US for the national row. Pattern: ^([0-9]{2}/[A-Za-z]{2})$. |
| `year` | number | No | SAIPE estimate year (directory saipe/datasets/<year>/<year>-state-and-county/). Default: the newest year directory. Positions verified against the 2019 and 2024 layout READMEs; lines that do not fit the layout are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "b21fb3a393fcd9ec431b0bf591d21ca857f9f6d15834f7ca9795496bdebe68fa",
  "file_name": "est25-ca.txt",
  "file_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25-ca.txt",
  "hash_source": "sha256:file_bytes",
  "last_modified": "2026-12-10T13:16:23Z",
  "observed_at_ms": 1797167748671,
  "publication_id": "saipe2025:est25-ca.txt:2026-12-10T13:16:23Z",
  "record": {
    "county_fips": "000",
    "file_tag": "est25-ca.txt 19NOV2026",
    "geo_id": "06000",
    "level": "state",
    "median_household_income": {
      "ci_lower": 101761,
      "ci_upper": 102539,
      "estimate": 102150
    },
    "name": "California",
    "postal": "CA",
    "poverty_age_0_17": {
      "ci_lower": 1082384,
      "ci_upper": 1137374,
      "estimate": 1109879,
      "percent": 13.8,
      "percent_ci_lower": 13.5,
      "percent_ci_upper": 14.1
    },
    "poverty_age_0_4": {
      "ci_lower": 254782,
      "ci_upper": 280266,
      "estimate": 267524,
      "percent": 13.5,
      "percent_ci_lower": 12.9,
      "percent_ci_upper": 14.1
    },
    "poverty_all_ages": {
      "ci_lower": 4355890,
      "ci_upper": 4460264,
      "estimate": 4408077,
      "percent": 11.4,
      "percent_ci_lower": 11.3,
      "percent_ci_upper": 11.5
    },
    "poverty_related_children_5_17": {
      "ci_lower": 786094,
      "ci_upper": 835192,
      "estimate": 810643,
      "percent": 13.5,
      "percent_ci_lower": 13.1,
      "percent_ci_upper": 13.9
    },
    "publication_id": "saipe2025:est25-ca.txt:2026-12-10T13:16:23Z",
    "retrieved_at": "2026-12-13T13:15:48Z",
    "source_record_id": "saipe2025:06000",
    "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25-ca.txt",
    "state_fips": "06",
    "year": 2025
  },
  "retrieved_at": "2026-12-13T13:15:48Z",
  "size_bytes": 15635,
  "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25-ca.txt",
  "year": 2025
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/saipe-get.json`](../../../catalog/models/census/saipe-get.json) · Store page: https://www.sandbase.ai/model/census/saipe-get
