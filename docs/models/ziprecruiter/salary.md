# ZipRecruiter Salary API: pricing, parameters and code examples

`ziprecruiter/salary` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

salary benchmark for a title and city; not a posting's salary (that is on the job card).

## Pricing

- **$0.01 per call** (USD)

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

The ZipRecruiter Salary API returns annual base salary estimates in USD across standard percentiles (10th, 25th, median, 75th, and 90th) for a specified job title. It accepts a required job title and an optional US city and state combination to produce local or national benchmarks. This endpoint provides broad market salary estimates rather than the stated compensation of a specific job posting.

### Use cases

- Benchmarking competitive compensation bands for newly created internal job requisitions.
- Comparing local market salary percentiles against national compensation baselines.
- Displaying estimated salary ranges on career guidance or job discovery portals.
- Evaluating regional cost-of-labor variations for a specific job title across US metropolitan areas.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "45539d52390fbcba0d4ca3296dc37c5719624f4f82e8c2a15f720493c2661f7f",
      "capability": "jobs/salary",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a45hoM9EEb9",
      "feedbackToken": "v1.WyI0NTUzOWQ1MjM5MGZiY2JhMGQ0Y2EzMjk2ZGMzN2M1NzE5NjI0ZjRmODJlOGMyYTE1ZjcyMDQ5M2MyNjYxZjdmIiwiemlwcmVjcnVpdGVyLWNvbSIsImpvYnMvc2FsYXJ5IiwxNzk3MTY4MjM4XQ.Vt1...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "ziprecruiter-com",
      "providerRequestId": "f0c24346-8aeb-4b01-8cf0-65d0e749ab97",
      "workflowRunId": "f0c24346-8aeb-4b01-8cf0-65d0e749ab97"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique string identifier assigned to the processed execution record. |
| `alexandria[].capability` | The specific capability name invoked for the query, such as 'jobs/salary'. |
| `alexandria[].error.code` | Machine-readable error classification string, such as 'not_found' when no salary data matches. |
| `alexandria[].error.message` | Human-readable explanation describing why the request did not return data. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 404. |
| `alexandria[].provider` | Identifier string for the upstream data provider handling the request. |
| `alexandria[].providerRequestId` | Tracking identifier for the specific request executed against the provider. |

### Notes

- To retrieve city-specific estimates, format the location parameter strictly as 'City, ST' with a two-letter state code; omit it entirely to fetch national estimates.
- If a title does not match an existing public salary record, the API returns an error object with status 404 and code 'not_found'.
- Use [ziprecruiter/suggest-titles](/apis/ziprecruiter/suggest-titles) to identify standard title keywords, or [ziprecruiter/job](/apis/ziprecruiter/job) if you require the stated compensation listed directly on an individual job posting.
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/salary.json`](../../../catalog/models/ziprecruiter/salary.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/salary
