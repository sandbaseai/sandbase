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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "4860700c04e5b081bccdf8447b3239da65fbf3574404d3421f701ccd5021aff6",
  "file_name": "est24-mt.txt",
  "file_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24-mt.txt",
  "hash_source": "sha256:file_bytes",
  "last_modified": "2026-01-27T15:47:47Z",
  "observed_at_ms": 1792345612128,
  "publication_id": "saipe2024:est24-mt.txt:2026-01-27T15:47:47Z",
  "record": {
    "county_fips": "031",
    "file_tag": "est24-mt.txt 07JAN2026",
    "geo_id": "30031",
    "level": "county",
    "median_household_income": {
      "ci_lower": 93786,
      "ci_upper": 108120,
      "estimate": 100953
    },
    "name": "Gallatin County",
    "postal": "MT",
    "poverty_age_0_17": {
      "ci_lower": 767,
      "ci_upper": 1725,
      "estimate": 1246,
      "percent": 5.5,
      "percent_ci_lower": 3.4,
      "percent_ci_upper": 7.6
    },
    "poverty_age_0_4": null,
    "poverty_all_ages": {
      "ci_lower": 6981,
      "ci_upper": 10459,
      "estimate": 8720,
      "percent": 7.1,
      "percent_ci_lower": 5.7,
      "percent_ci_upper": 8.5
    },
    "poverty_related_children_5_17": {
      "ci_lower": 486,
      "ci_upper": 1218,
      "estimate": 852,
      "percent": 5,
      "percent_ci_lower": 2.9,
      "percent_ci_upper": 7.1
    },
    "publication_id": "saipe2024:est24-mt.txt:2026-01-27T15:47:47Z",
    "retrieved_at": "2026-10-18T17:46:52Z",
    "source_record_id": "saipe2024:30031",
    "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24-mt.txt",
    "state_fips": "30",
    "year": 2024
  },
  "retrieved_at": "2026-10-18T17:46:52Z",
  "size_bytes": 15105,
  "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24-mt.txt",
  "year": 2024
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/saipe-get.json`](../../../catalog/models/census/saipe-get.json) · Store page: https://www.sandbase.ai/model/census/saipe-get
