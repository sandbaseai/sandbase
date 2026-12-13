# ZipRecruiter Company Jobs API: pricing, parameters and code examples

`ziprecruiter/company-jobs` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_jobs, with the company slug from a card's company_url (e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/company-jobs", "company_slug": "YO-AI-Labs", "location": "Austin, TX"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/company-jobs', {'company_slug': 'YO-AI-Labs', 'location': 'Austin, TX'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/company-jobs", {
  "company_slug": "YO-AI-Labs",
  "location": "Austin, TX"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/company-jobs", sandbase.Params{
	"company_slug": "YO-AI-Labs",
	"location": "Austin, TX",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `location` | string | yes | US city and two-letter state, "City, ST".  |
| `company_slug` | string | yes | Company slug as it appears in /co/<slug>/Jobs, e.g. YO-AI-Labs. Pattern: ^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$.  |
| `radius_miles` | number |  | Search radius around the city in miles (site default 25).  |

## Details

The ZipRecruiter Company Jobs API returns up to 20 open job listings for a specific employer near a US city, along with the company's total job count. It requires the employer's company slug and a target location, with an optional search radius.

### Use cases

- List all localized job openings for a specific company identified through general job search results.
- Track local hiring demand and active department vacancies for a competitor in a target city.
- Verify whether an employer is currently hiring within a specific mileage radius of a metropolitan area.
- Feed company-specific career board postings into a regional recruiting dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_slug": "YO-AI-Labs", "location": "Austin, TX"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_slug` | string | Yes | Company slug as it appears in /co/<slug>/Jobs, e.g. YO-AI-Labs. Pattern: ^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$. |
| `location` | string | Yes | US city and two-letter state, "City, ST". |
| `radius_miles` | number | No | Search radius around the city in miles (site default 25). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "03b7b89eceff6832fa6669863c2963f435f32a8528a537d672625f0e9589c8a5",
      "capability": "jobs/company_jobs",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a_vwMN5D9tA",
      "feedbackToken": "v1.WyIwM2I3Yjg5ZWNlZmY2ODMyZmE2NjY5ODYzYzI5NjNmNDM1ZjMyYTg1MjhhNTM3ZDY3MjYyNWYwZTk1ODljOGE1IiwiemlwcmVjcnVpdGVyLWNvbSIsImpvYnMvY29tcGFueV9qb2JzIiwxNzk3MTY4Mj...",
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
      "providerRequestId": "ed5f542f-230e-4b47-a26d-b14c720ac3c4",
      "workflowRunId": "ed5f542f-230e-4b47-a26d-b14c720ac3c4"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of capability execution objects containing response metadata, payload data, or error details. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the execution record. |
| `alexandria[].capability` | Name of the invoked endpoint capability, formatted as 'jobs/company_jobs'. |
| `alexandria[].error.code` | Machine-readable error string, such as 'not_found' when the company or location does not exist. |
| `alexandria[].error.message` | Plain-language explanation of why the request could not be fulfilled. |
| `alexandria[].error.status` | HTTP status code integer associated with the error condition, such as 404. |
| `alexandria[].provider` | Platform identifier string indicating the source domain, 'ziprecruiter-com'. |
| `alexandria[].workflowRunId` | UUID tracking the execution run of the request. |
| `creditsCost` | Integer cost unit deducted for running the query. |

### Notes

- The `company_slug` must follow the format found in ZipRecruiter URLs (e.g., 'YO-AI-Labs' from `/co/YO-AI-Labs/Jobs`), which can be obtained from [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs).
- `location` expects a US city and two-letter state abbreviation formatted strictly as 'City, ST'.
- `radius_miles` accepts a numeric distance to search around the city, defaulting to 25 miles if omitted.
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/company-jobs.json`](../../../catalog/models/ziprecruiter/company-jobs.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/company-jobs
