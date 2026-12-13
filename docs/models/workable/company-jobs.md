# Workable Company Jobs API: pricing, parameters and code examples

`workable/company-jobs` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/company-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/company-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/company-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/company-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Short company id from jobs.workable.com/company/<id>/, or the account UUID search returns as company.id. Pattern: ^[A-Za-z0-9-]{8,64}$.  |
| `url` | string |  | Pasted company page URL instead of id.  |
| `cursor` | string |  | next_cursor from the previous page; return the same id or url with it.  |

## Details

This API retrieves an employer's public Workable job board profile and its active job postings. It requires either an employer identifier (`id`), which can be a short company slug or an account UUID, or a full company URL (`url`). Results include company metadata such as name, website, and logo, along with up to 20 postings per page.

### Use cases

- Fetch all public job board postings for a specific company discovered through search.
- Extract an employer's profile metadata including website, logo, and overview text from a Workable URL.
- Track an employer's total active hiring volume across pages over time.
- Ingest an employer's public listings into a job board or talent database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page; return the same id or url with it. |
| `id` | string | No | Short company id from jobs.workable.com/company/<id>/, or the account UUID search returns as company.id. Pattern: ^[A-Za-z0-9-]{8,64}$. |
| `url` | string | No | Pasted company page URL instead of id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "46d687510dcc0c422a4b02cef52b8ecc6eac9612f173251447edffa53a3fcc5a",
      "capability": "jobs/company_jobs",
      "error": {
        "code": "missing_option",
        "message": "jobs/company_jobs requires one of id or url.",
        "status": 400
      },
      "feedbackRef": "azOClyb29WP",
      "feedbackToken": "v1.WyI0NmQ2ODc1MTBkY2MwYzQyMmE0YjAyY2VmNTJiOGVjYzZlYWM5NjEyZjE3MzI1MTQ0N2VkZmZhNTNhM2ZjYzVhIiwid29ya2FibGUiLCJqb2JzL2NvbXBhbnlfam9icyIsMTc5NzE1MDYzM10.IkfM9e...",
      "provider": "workable"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | A 64-character hexadecimal transaction identifier for the operation. |
| `alexandria[].capability` | The specific job endpoint capability executed by the system. |
| `alexandria[].error.code` | Machine-readable error identifier returned when a request fails validation. |
| `alexandria[].error.message` | Human-readable description explaining why the request failed. |
| `alexandria[].error.status` | Numeric HTTP status code representing the error state. |
| `alexandria[].feedbackRef` | Alphanumeric reference string used to track and trace the request execution. |
| `alexandria[].provider` | The name of the platform targeted by the capability. |

### Notes

- Requests require either `id` (an 8- to 64-character alphanumeric slug or UUID) or `url`; omitting both results in a 400 validation error.
- To paginate through results, pass the returned `next_cursor` into the `cursor` parameter while keeping the original `id` or `url` unchanged.
- Use [workable/board-job](/apis/workable/board-job) to fetch the full text and details of individual postings returned in the list.
- For postings published on an organization's standalone career site rather than the public board, use [workable/employer-jobs](/apis/workable/employer-jobs).
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/company-jobs.json`](../../../catalog/models/workable/company-jobs.json) · Store page: https://www.sandbase.ai/model/workable/company-jobs
