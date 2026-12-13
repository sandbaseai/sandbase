# SmartRecruiters List Company Jobs API: pricing, parameters and code examples

`smartrecruiters/list-company-jobs` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To enumerate a company's openings, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/list-company-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('smartrecruiters/list-company-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("smartrecruiters/list-company-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "smartrecruiters/list-company-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/smartrecruiters/list-company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted company URL: careers.smartrecruiters.com/<company>[/<brand page>], jobs.smartrecruiters.com/<company>, or api.smartrecruiters.com/v1/companies/<company>/postings (parsed only; the API host is never contacted).…  |
| `query` | string |  | Keywords, as typed into the career site's search box.  |
| `cursor` | string |  | next_cursor from the previous call; omit to start. Pattern: ^[0-9]{1,5}(\.[0-9]{1,5}\.[0-9]{1,5})?$.  |
| `company` | string |  | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern:…  |
| `location` | string |  | Case-insensitive text matched against each posting's location (city, region, country, or the career-site group heading), e.g. Bangalore.  |

## Details

This API retrieves active job postings for a specific company hosted on SmartRecruiters, with optional keyword and location filters. Requests require either a company identifier or a SmartRecruiters careers URL, returning job postings along with pagination tokens for large organizations.

### Use cases

- Enumerate all active job postings for an employer from a pasted SmartRecruiters career site URL.
- Filter a target company's current job openings by specific city or job title keywords.
- Collect posting IDs from an organization to retrieve full descriptions using [smartrecruiters/get-job](/apis/smartrecruiters/get-job).
- Track hiring volume and location expansion for specific target employers over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/list-company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | No | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern: ^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$. |
| `cursor` | string | No | next_cursor from the previous call; omit to start. Pattern: ^[0-9]{1,5}(\.[0-9]{1,5}\.[0-9]{1,5})?$. |
| `location` | string | No | Case-insensitive text matched against each posting's location (city, region, country, or the career-site group heading), e.g. Bangalore. |
| `query` | string | No | Keywords, as typed into the career site's search box. |
| `url` | string | No | A pasted company URL: careers.smartrecruiters.com/<company>[/<brand page>], jobs.smartrecruiters.com/<company>, or api.smartrecruiters.com/v1/companies/<company>/postings (parsed only; the API host is never contacted). Exactly one of company or url. Pattern: ^https?://((jobs/careers/www/api)\.)?smartrecruiters\.com/[A-Za-z0-9]. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "fa6771310c66cf485d236a352705ceec7713a73b07a8a7394909bad45fc31c91",
      "capability": "jobs/list_company_jobs",
      "error": {
        "code": "missing_option",
        "message": "jobs/list_company_jobs requires one of company or url.",
        "status": 400
      },
      "feedbackRef": "aFss8EgWPEZ",
      "feedbackToken": "v1.WyJmYTY3NzEzMTBjNjZjZjQ4NWQyMzZhMzUyNzA1Y2VlYzc3MTNhNzNiMDdhOGE3Mzk0OTA5YmFkNDVmYzMxYzkxIiwic21hcnRyZWNydWl0ZXJzLWNvbSIsImpvYnMvbGlzdF9jb21wYW55X2pvYnMiLD...",
      "provider": "smartrecruiters-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the capability execution. |
| `alexandria[].capability` | The internal capability name executed for the query, such as 'jobs/list_company_jobs'. |
| `alexandria[].provider` | The platform identifier targeted by the capability, e.g., 'smartrecruiters-com'. |
| `alexandria[].error.code` | Machine-readable error identifier indicating why the request failed, such as 'missing_option'. |
| `alexandria[].error.message` | Plain text description of the error and which parameters are missing or invalid. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for bad input parameters. |

### Notes

- Exactly one of 'company' or 'url' must be provided; use [smartrecruiters/find-companies](/apis/smartrecruiters/find-companies) to look up company identifiers.
- Companies with 100 or fewer postings return in a single call; larger catalogs paginate up to 8 site pages per request using 'cursor' until 'next_cursor' is null.
- To access full role descriptions, structured requirements, and salary details for retrieved openings, pass the posting IDs to [smartrecruiters/get-job](/apis/smartrecruiters/get-job).
- Data comes from SmartRecruiters and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/list-company-jobs.json`](../../../catalog/models/smartrecruiters/list-company-jobs.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/list-company-jobs
