# ZipRecruiter Job API: pricing, parameters and code examples

`ziprecruiter/job` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_jobs or company_jobs, with a card's url.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/job", "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/job', {'url': 'https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/job", {
  "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/job", sandbase.Params{
	"url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>.  |

## Details

The ZipRecruiter Job API retrieves full listing details from a specific ZipRecruiter job posting page. It requires a complete ZipRecruiter job detail URL containing the posting's 16-character hexadecimal job ID parameter. The returned payload includes employer attributes, compensation ranges, employment terms, O*NET categories, and the job description.

### Use cases

- Extracting structured salary ranges, employment types, and requirements for a specific job listing.
- Fetching the full HTML job description and application routing details after discovering listings via search endpoints.
- Checking whether a targeted job posting remains open or has expired and closed.
- Collecting employer organizational metadata such as industry, size, and headquarters location from a posting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f80053967bd6e71b2add7dd327b1578ea3bac053f1c628d936b51285aed7bdde",
      "capability": "jobs/job",
      "error": {
        "code": "not_found",
        "message": "ziprecruiter: job d3beefb5d4f1b7ff has no posting data on its page, which the site marks noindex; the listing has closed or expired",
        "status": 404
      },
      "feedbackRef": "a1NBB3R20xl",
      "feedbackToken": "v1.WyJmODAwNTM5NjdiZDZlNzFiMmFkZDdkZDMyN2IxNTc4ZWEzYmFjMDUzZjFjNjI4ZDkzNmI1MTI4NWFlZDdiZGRlIiwiemlwcmVjcnVpdGVyLWNvbSIsImpvYnMvam9iIiwxNzk3MTY4MjM2XQ.OgI3pNo...",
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
      "providerRequestId": "d670363a-aac2-499a-9ae8-c820ce4c57e6",
      "workflowRunId": "d670363a-aac2-499a-9ae8-c820ce4c57e6"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier string representing the processing task for the requested posting. |
| `alexandria[].capability` | The capability name executed for the request, set to jobs/job. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why data was not returned, such as not_found. |
| `alexandria[].error.message` | Human-readable description explaining the status or failure reason, including listing closure status. |
| `alexandria[].error.status` | HTTP-style status code representing the outcome of the job lookup. |
| `alexandria[].provider` | The domain source key associated with the job posting, set to ziprecruiter-com. |
| `alexandria[].providerRequestId` | Unique identifier tracking the specific request execution. |

### Notes

- The input url must follow the pattern `https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>` containing an active 16-character hex job identifier.
- Job postings can be initially discovered via [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs) or [ziprecruiter/company-jobs](/apis/ziprecruiter/company-jobs) to obtain valid target URLs.
- If a listing has expired, closed, or is marked noindex by ZipRecruiter, the endpoint returns an error object with status 404 and code `not_found`.
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/job.json`](../../../catalog/models/ziprecruiter/job.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/job
