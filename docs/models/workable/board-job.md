# Workable Board Job API: pricing, parameters and code examples

`workable/board-job` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full text of a posting found with search.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/board-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/board-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/board-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/board-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/board-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Job UUID from search, or the short id in jobs.workable.com/view/<id>/. Pattern: ^[A-Za-z0-9-]{8,64}$.  |
| `url` | string |  | Url.  |

## Details

The Workable Board Job API retrieves full details for a single posting published on the public Workable job board. It returns the job title, HTML description, requirements, benefits, location, department, timestamps, and application link. The endpoint requires either the job's identifier (`id`) or its full posting URL (`url`).

### Use cases

- Fetching the full job description and requirements for a posting found via workable/search.
- Extracting external application links and submission URLs for individual Workable listings.
- Parsing compensation, benefits, and location data from a specific Workable job board URL.
- Tracking requirement or status updates for an active job posting using its short ID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/board-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Job UUID from search, or the short id in jobs.workable.com/view/<id>/. Pattern: ^[A-Za-z0-9-]{8,64}$. |
| `url` | string | No | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2863f30bc9cecee5b43f0ce0f61c06cb47e1c1bac93693960dac6d57966ec0fd",
      "capability": "jobs/board_job",
      "error": {
        "code": "missing_option",
        "message": "jobs/board_job requires one of id or url.",
        "status": 400
      },
      "feedbackRef": "acdkWEs75Jq",
      "feedbackToken": "v1.WyIyODYzZjMwYmM5Y2VjZWU1YjQzZjBjZTBmNjFjMDZjYjQ3ZTFjMWJhYzkzNjkzOTYwZGFjNmQ1Nzk2NmVjMGZkIiwid29ya2FibGUiLCJqb2JzL2JvYXJkX2pvYiIsMTc5NzE1MDYzM10._ak9G5-avv...",
      "provider": "workable"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider execution outcomes and responses. |
| `alexandria[].alexandriaId` | Hexadecimal string identifying the execution record. |
| `alexandria[].capability` | Identifier for the executed capability, such as jobs/board_job. |
| `alexandria[].provider` | Identifier for the service provider targeted by the request. |
| `alexandria[].error.code` | Error code classification returned when a request fails validation or execution. |
| `alexandria[].error.message` | Plain text description of the error. |
| `alexandria[].error.status` | HTTP status code representing the error outcome, such as 400. |
| `alexandria[].feedbackRef` | Reference string for tracking feedback or reporting errors on the execution. |

### Notes

- Requests require providing either `id` (an 8 to 64 character alphanumeric or UUID string) or `url`; omitting both returns a 400 `missing_option` error.
- Use this endpoint for postings on the public `jobs.workable.com` domain discovered via [workable/search](/apis/workable/search).
- For job postings published directly on an organization's custom careers subdomain, use [workable/employer-job](/apis/workable/employer-job) instead.
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/board-job.json`](../../../catalog/models/workable/board-job.json) · Store page: https://www.sandbase.ai/model/workable/board-job
