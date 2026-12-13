# Workable Employer Jobs API: pricing, parameters and code examples

`workable/employer-jobs` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List an employer's open roles when you know its Workable account slug or careers URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/employer-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/employer-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/employer-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted careers page URL (apply.workable.com/<account>/, <account>.workable.com, a /j/<SHORTCODE> link or an /api/v1/widget/accounts/<account> URL) instead of account.  |
| `city` | string |  | City name as the careers page spells it; needs country_code.  |
| `query` | string |  | Query.  |
| `cursor` | string |  | next_cursor from the previous page; return the same filters with it.  |
| `region` | string |  | State or region name as the careers page spells it; needs country_code.  |
| `account` | string |  | Employer slug as in apply.workable.com/<account>/. Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |
| `worktype` | array |  | Worktype.  |
| `workplace` | array |  | Workplace.  |
| `country_code` | string |  | ISO 3166-1 alpha-2 country, e.g. US, GR. Pattern: ^[A-Z]{2}$.  |

## Details

This API retrieves active job listings from an employer's Workable careers page. Requests require either an employer account slug or a direct careers page URL, with optional filters for keyword, location, work type, and workplace setup. Results return up to 10 postings per page with pagination support.

### Use cases

- Sync an employer's active Workable job openings into an external job board or aggregator.
- Monitor newly posted roles at specific target companies by department or city.
- Filter an employer's catalog of roles to isolate remote or hybrid openings.
- Verify whether a specific position is still open before redirecting job seekers to apply.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Employer slug as in apply.workable.com/<account>/. Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `city` | string | No | City name as the careers page spells it; needs country_code. |
| `country_code` | string | No | ISO 3166-1 alpha-2 country, e.g. US, GR. Pattern: ^[A-Z]{2}$. |
| `cursor` | string | No | next_cursor from the previous page; return the same filters with it. |
| `query` | string | No | Query. |
| `region` | string | No | State or region name as the careers page spells it; needs country_code. |
| `url` | string | No | Pasted careers page URL (apply.workable.com/<account>/, <account>.workable.com, a /j/<SHORTCODE> link or an /api/v1/widget/accounts/<account> URL) instead of account. |
| `workplace` | array<string> | No | Workplace. |
| `worktype` | array<string> | No | Worktype. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "cea8081efdb7227cad8417c89d1acc1675c938e8453adab6e2583f6a3a882058",
      "capability": "jobs/employer_jobs",
      "error": {
        "code": "missing_option",
        "message": "jobs/employer_jobs requires one of account or url.",
        "status": 400
      },
      "feedbackRef": "aH7x0oQFSQs",
      "feedbackToken": "v1.WyJjZWE4MDgxZWZkYjcyMjdjYWQ4NDE3Yzg5ZDFhY2MxNjc1YzkzOGU4NDUzYWRhYjZlMjU4M2Y2YTNhODgyMDU4Iiwid29ya2FibGUiLCJqb2JzL2VtcGxveWVyX2pvYnMiLDE3OTcxNTA2MzNd.O-A9Y...",
      "provider": "workable"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique request execution identifier. |
| `alexandria[].capability` | The platform operation or capability executed, such as jobs/employer_jobs. |
| `alexandria[].error.code` | Error identifier indicating why a request failed validation or execution. |
| `alexandria[].error.message` | Human-readable explanation of the error condition. |
| `alexandria[].error.status` | HTTP status code associated with the error response. |
| `alexandria[].feedbackRef` | Short tracking reference string for logging and feedback. |
| `alexandria[].feedbackToken` | Signed token encoding request metadata for debugging and feedback. |
| `alexandria[].provider` | Name of the underlying service provider (workable). |

### Notes

- Requests must include either account or url; passing neither returns a missing_option error.
- Filters for city or region must be accompanied by a valid two-letter ISO 3166-1 country_code.
- To paginate through results, pass the returned next_cursor back in cursor alongside the same filter parameters.
- To fetch complete job description text or account-level metadata, use [workable/employer-job](/apis/workable/employer-job) or [workable/employer](/apis/workable/employer).
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/employer-jobs.json`](../../../catalog/models/workable/employer-jobs.json) · Store page: https://www.sandbase.ai/model/workable/employer-jobs
