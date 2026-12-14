# ZipRecruiter Salary API: pricing, parameters and code examples

`ziprecruiter/salary` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

salary benchmark for a title and city; not a posting's salary (that is on the job card).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/salary", "title": "Software Engineer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/salary', {'title': 'Software Engineer'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/salary", {
  "title": "Software Engineer"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/salary", sandbase.Params{
	"title": "Software Engineer",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/salary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `title` | string | yes | Job title words, e.g. "software engineer".  |
| `location` | string |  | US city and two-letter state, "City, ST". Omit for the national estimate.  |

## Details

This API returns annual base salary estimates and percentiles for a given job title either across the United States or within a specified city. It accepts a job title and an optional US city and state parameter. The endpoint provides aggregate market compensation benchmarks rather than salaries for individual job listings.

### Use cases

- Benchmarking internal compensation bands against local market rates for a specific role.
- Displaying estimated salary ranges to job seekers searching by role and metropolitan area.
- Comparing regional labor cost variations between different US cities for workforce planning.
- Evaluating candidate salary expectations against 10th-through-90th percentile market distribution data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/salary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Austin, TX", "title": "Software Engineer"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | No | US city and two-letter state, "City, ST". Omit for the national estimate. |
| `title` | string | Yes | Job title words, e.g. "software engineer". |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "currency": "USD",
  "location": "Austin, TX, US",
  "median": 146173,
  "observed_at_ms": 1797262570895,
  "percentile_10": 94625,
  "percentile_25": 118900,
  "percentile_75": 171400,
  "percentile_90": 203123,
  "period": "P1Y",
  "source_url": "https://www.ziprecruiter.com/Salaries/Software-Engineer-Salary-in-Austin,TX",
  "title": "Software Engineer"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `currency` | Three-letter ISO currency code for the reported salary figures, such as USD. |
| `location` | Geographic area for the benchmark, formatted as city, state abbreviation, and country code. |
| `median` | Estimated median annual base salary in whole currency units. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the benchmark data was captured. |
| `percentile_10` | Estimated 10th percentile annual base salary. |
| `percentile_25` | Estimated 25th percentile annual base salary. |
| `percentile_75` | Estimated 75th percentile annual base salary. |
| `percentile_90` | Estimated 90th percentile annual base salary. |
| `period` | ISO 8601 duration code indicating the payment interval, such as P1Y for annual. |
| `source_url` | Public URL of the ZipRecruiter salary report page corresponding to the query. |

### Notes

- Format the location parameter as "City, ST" (e.g., "Austin, TX"); omit the field entirely to return national estimates.
- This endpoint provides aggregated role benchmarks; to retrieve salary details for a specific active posting, use [ziprecruiter/job](/apis/ziprecruiter/job).
- Standardize role and market search inputs using [ziprecruiter/suggest-titles](/apis/ziprecruiter/suggest-titles) and [ziprecruiter/suggest-locations](/apis/ziprecruiter/suggest-locations).
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/salary.json`](../../../catalog/models/ziprecruiter/salary.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/salary
