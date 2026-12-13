# SmartRecruiters Get Job API: pricing, parameters and code examples

`smartrecruiters/get-job` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

For a pasted posting URL in any SmartRecruiters shape (jobs.smartrecruiters.com/<company>/<id>-<slug>, /ni/<company>/<uuid>, /oneclick-ui/company/<company>/publication/<uuid>, www.smartrecruiters.com/<company>/<id>,…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/get-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('smartrecruiters/get-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("smartrecruiters/get-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "smartrecruiters/get-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/smartrecruiters/get-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted posting, apply or publication URL in any SmartRecruiters shape; api. and www. URLs are parsed only, the program reads the posting from jobs.smartrecruiters.com. Exactly one of url or company and job_id.…  |
| `job_id` | string |  | Numeric posting id (the digits before the slug in the posting URL) or the posting's publication UUID. Pattern: ^([0-9]{6,20}\|[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12})$.  |
| `company` | string |  | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern:…  |

## Details

This API retrieves detailed information for a single job posting hosted on SmartRecruiters, including the title, requisition reference, structured location, salary data, description text, and apply links. Requests require either a direct posting or publication URL, or both a company identifier and a job ID or publication UUID. It accepts URLs from standard posting pages, career portals, and one-click application links.

### Use cases

- Extract structured descriptions and salary disclosures from a pasted SmartRecruiters candidate URL.
- Fetch workplace details and requisition data using job IDs discovered via smartrecruiters/search-jobs.
- Synchronize application links and posting dates into an internal hiring tracker.
- Resolve publication UUIDs from one-click application pages to access full job specifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | No | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern: ^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$. |
| `job_id` | string | No | Numeric posting id (the digits before the slug in the posting URL) or the posting's publication UUID. Pattern: ^([0-9]{6,20}/[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12})$. |
| `url` | string | No | A pasted posting, apply or publication URL in any SmartRecruiters shape; api. and www. URLs are parsed only, the program reads the posting from jobs.smartrecruiters.com. Exactly one of url or company and job_id. Pattern: ^https?://((jobs/careers/www/api)\.)?smartrecruiters\.com/[A-Za-z0-9]. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "9748ed8470b34d249e41ec058e914407d693822c6415d58fd98e1461b737c04a",
      "capability": "jobs/get_job",
      "error": {
        "code": "missing_option",
        "message": "jobs/get_job requires one of company or job_id or url.",
        "status": 400
      },
      "feedbackRef": "aweKNJAPa-0",
      "feedbackToken": "v1.WyI5NzQ4ZWQ4NDcwYjM0ZDI0OWU0MWVjMDU4ZTkxNDQwN2Q2OTM4MjJjNjQxNWQ1OGZkOThlMTQ2MWI3MzdjMDRhIiwic21hcnRyZWNydWl0ZXJzLWNvbSIsImpvYnMvZ2V0X2pvYiIsMTc5NzE1MDYxNF...",
      "provider": "smartrecruiters-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of execution payloads and response objects returned for the query. |
| `alexandria[].alexandriaId` | A unique hex identifier representing the specific execution record. |
| `alexandria[].capability` | The specific internal capability executed, such as 'jobs/get_job'. |
| `alexandria[].provider` | The platform identifier for the source system, returned as 'smartrecruiters-com'. |
| `alexandria[].error.code` | A machine-readable error token describing the failure condition, such as 'missing_option'. |
| `alexandria[].error.message` | A descriptive error message explaining missing or invalid request parameters. |
| `alexandria[].error.status` | The numeric HTTP status code associated with the error condition, such as 400. |

### Notes

- Requests require either a valid SmartRecruiters URL in `url` or both `company` and `job_id`; omitting both causes a 400 validation error.
- The `job_id` parameter accepts both numeric IDs (6 to 20 digits) and 36-character publication UUIDs.
- You can discover valid company slugs and job IDs by using [smartrecruiters/list-company-jobs](/apis/smartrecruiters/list-company-jobs) or [smartrecruiters/search-jobs](/apis/smartrecruiters/search-jobs).
- Data comes from SmartRecruiters and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/get-job.json`](../../../catalog/models/smartrecruiters/get-job.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/get-job
