# Workday Jobs Get Job API: pricing, parameters and code examples

`workday-jobs/get-job` · data API · Workday · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

With a pasted Workday posting URL, or career_site plus an external_path from search_jobs.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workday-jobs/get-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workday-jobs/get-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workday-jobs/get-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workday-jobs/get-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workday-jobs/get-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A Workday posting URL: https://{tenant}.wd{N}.myworkdayjobs.com/[locale/]{site}/job/{location}/{posting} or .../{site}/details/{posting}, or the myworkdaysite.com equivalent. Alternative to career_site + external_path.  |
| `career_site` | string |  | Any URL of a Workday career site: https://{tenant}.wd{N}.myworkdayjobs.com/{site} (an /en-US/-style locale segment, a search-results URL with ?q= and facet parameters, or a posting URL are fine) or…  |
| `external_path` | string |  | A search_jobs external_path, e.g. /job/US-CA-Santa-Clara/Senior-Engineer_JR2025114. Requires career_site.  |

## Details

The Workday Jobs Get Job API extracts full details for a single job posting hosted on Workday, including titles, descriptions, locations, remote types, and requisition IDs. Requests require either a direct job posting URL or a base career site URL paired with an external job path.

### Use cases

- Extract full job descriptions and HTML formatting from a pasted Workday posting link.
- Retrieve structured requisition IDs, hiring entities, and apply links for an automated job board ingestion pipeline.
- Check location types, remote eligibility, and time commitments for specific Workday listings.
- Fetch updated posting dates and job statuses using external paths discovered via search endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workday-jobs/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `career_site` | string | No | Any URL of a Workday career site: https://{tenant}.wd{N}.myworkdayjobs.com/{site} (an /en-US/-style locale segment, a search-results URL with ?q= and facet parameters, or a posting URL are fine) or https://wd{N}.myworkdaysite.com/recruiting/{tenant}/{site}. |
| `external_path` | string | No | A search_jobs external_path, e.g. /job/US-CA-Santa-Clara/Senior-Engineer_JR2025114. Requires career_site. |
| `url` | string | No | A Workday posting URL: https://{tenant}.wd{N}.myworkdayjobs.com/[locale/]{site}/job/{location}/{posting} or .../{site}/details/{posting}, or the myworkdaysite.com equivalent. Alternative to career_site + external_path. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6c6cd17e6eef78552ae70138fc173e7447cace1b8948c11965a4f16e45e45628",
      "capability": "jobs/get_job",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: url: give a Workday posting url, or career_site with external_path",
        "status": 400
      },
      "feedbackRef": "aWKkOsMjrYC",
      "feedbackToken": "v1.WyI2YzZjZDE3ZTZlZWY3ODU1MmFlNzAxMzhmYzE3M2U3NDQ3Y2FjZTFiODk0OGMxMTk2NWE0ZjE2ZTQ1ZTQ1NjI4IiwibXl3b3JrZGF5am9icy1jb20iLCJqb2JzL2dldF9qb2IiLDE3OTcxNTA1OTdd.E...",
      "provider": "myworkdayjobs-com",
      "providerRequestId": "6f58ac42-19c3-4739-8605-6042c0d6f585",
      "workflowRunId": "6f58ac42-19c3-4739-8605-6042c0d6f585"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects returned for the job extraction execution. |
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier representing the platform transaction. |
| `alexandria[].capability` | The specific operation executed by the API, such as jobs/get_job. |
| `alexandria[].error.code` | Machine-readable string identifying the error category, such as invalid_option. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed and which input parameters were missing or invalid. |
| `alexandria[].error.status` | HTTP status code integer associated with the execution error, such as 400. |
| `alexandria[].provider` | The internal provider slug handling the request, such as myworkdayjobs-com. |
| `alexandria[].workflowRunId` | UUID identifying the specific backend workflow execution run. |

### Notes

- Requests require either a full Workday posting URL in 'url' or both 'career_site' and 'external_path' together.
- Acceptable URL formats include standard myworkdayjobs.com domain patterns as well as myworkdaysite.com recruiting URLs.
- Sending an empty JSON request body results in an invalid_option error with an HTTP 400 status.
- Data comes from Workday Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workday-jobs/get-job.json`](../../../catalog/models/workday-jobs/get-job.json) · Store page: https://www.sandbase.ai/model/workday-jobs/get-job
