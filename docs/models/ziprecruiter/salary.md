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
  -d '{"model": "ziprecruiter/salary", "title": "Video Recorder - Remote"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/salary', {'title': 'Video Recorder - Remote'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/salary", {
  "title": "Video Recorder - Remote"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/salary", sandbase.Params{
	"title": "Video Recorder - Remote",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/salary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `title` | string | yes | Job title words, e.g. "software engineer".  |
| `location` | string |  | US city and two-letter state, "City, ST". Omit for the national estimate.  |

## Details

ZipRecruiter's annual base salary estimate for a job title in a US city (or nationally): 10th/25th/median/75th/90th percentiles in USD per year, from the Occupation JSON-LD of the public /Salaries/<Title>-Salary-in-<City>,<ST> page.

### When to use

salary benchmark for a title and city; not a posting's salary (that is on the job card).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/salary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "Video Recorder - Remote"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | No | US city and two-letter state, "City, ST". Omit for the national estimate. |
| `title` | string | Yes | Job title words, e.g. "software engineer". |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "currency": "USD",
  "location": "Austin, TX, US",
  "median": 146227,
  "observed_at_ms": 1789907496443,
  "percentile_10": 94660,
  "percentile_25": 118900,
  "percentile_75": 171500,
  "percentile_90": 203197,
  "period": "P1Y",
  "source_url": "https://www.ziprecruiter.com/Salaries/Software-Engineer-Salary-in-Austin,TX",
  "title": "Software Engineer"
}
```

### Notes

- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/salary.json`](../../../catalog/models/ziprecruiter/salary.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/salary
