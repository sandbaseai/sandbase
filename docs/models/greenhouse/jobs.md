# Greenhouse Jobs API: pricing, parameters and code examples

`greenhouse/jobs` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here with a board token to enumerate every opening with id, title, location, requisition id, dates and the public job URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `page` | number |  | 1-based page over the (filtered) list; pass next_page back here.  |
| `keyword` | string |  | Case-insensitive substring matched against title and location by this program (the API has no filter). Whitespace-only is rejected.  |
| `per_page` | number |  | Items per page.  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

Returns all open job postings for a specified Greenhouse job board, including job titles, locations, requisition IDs, and public posting URLs. It requires either an employer board token or a valid Greenhouse board URL, with optional pagination and keyword filtering.

### Use cases

- Scraping an entire company's active Greenhouse listings into an external job directory.
- Monitoring new job postings and role availability for a specific employer over time.
- Filtering openings by title or location substring before fetching full job details.
- Collecting job IDs to query application requirements and full descriptions via the Greenhouse Job endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `keyword` | string | No | Case-insensitive substring matched against title and location by this program (the API has no filter). Whitespace-only is rejected. |
| `page` | number | No | 1-based page over the (filtered) list; pass next_page back here. |
| `per_page` | number | No | Items per page. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d46b49a12cfd203ced44a31128a32091d3a016fdbf5810cb454a79b9ac0177a2",
      "capability": "jobs/jobs",
      "error": {
        "code": "missing_option",
        "message": "jobs/jobs requires one of board_token or url.",
        "status": 400
      },
      "feedbackRef": "ahMGnVRW5GC",
      "feedbackToken": "v1.WyJkNDZiNDlhMTJjZmQyMDNjZWQ0NGEzMTEyOGEzMjA5MWQzYTAxNmZkYmY1ODEwY2I0NTRhNzliOWFjMDE3N2EyIiwiZ3JlZW5ob3VzZS1pbyIsImpvYnMvam9icyIsMTc5NzE1MDU4OV0._QBRHYy-qS...",
      "provider": "greenhouse-io"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | A list of execution results and status objects returned for the request. |
| `alexandria[].alexandriaId` | A unique hex-encoded transaction identifier for the request execution. |
| `alexandria[].capability` | The specific capability invoked, matching the job listing service format 'jobs/jobs'. |
| `alexandria[].error` | An object detailing any error encountered during processing, present on failure. |
| `alexandria[].error.code` | A machine-readable string identifying the error type, such as 'missing_option'. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 400. |
| `alexandria[].feedbackRef` | A short reference string used for logging and tracking provider requests. |
| `alexandria[].provider` | The service provider queried, set to 'greenhouse-io'. |

### Notes

- You must supply either `board_token` or `url`; omitting both results in a 400 error.
- Pagination is 1-based using `page` and `per_page`, where successful responses yield a `next_page` value to pass forward.
- The `keyword` parameter applies a case-insensitive substring filter over job titles and locations.
- To access full job descriptions and application forms, query [greenhouse/job](/apis/greenhouse/job) using the IDs returned here, or use [greenhouse/search](/apis/greenhouse/search) for department-level filtering.
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/jobs.json`](../../../catalog/models/greenhouse/jobs.json) · Store page: https://www.sandbase.ai/model/greenhouse/jobs
