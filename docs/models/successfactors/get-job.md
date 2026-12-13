# SuccessFactors Jobs Get Job API: pricing, parameters and code examples

`successfactors/get-job` · data API · SAP SuccessFactors · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs job_id.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "successfactors/get-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('successfactors/get-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("successfactors/get-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "successfactors/get-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/successfactors/get-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A posting URL: https://{career site}/[site path/]job/{slug}/{id}/, where id is numeric (1425737233) or requisition id plus locale (141923-en_US). Alternative to career_site + job_id.  |
| `job_id` | string |  | A search_jobs job_id. Requires career_site. Pattern: ^[0-9]{1,15}(-[a-z]{2,3}_[A-Z]{2})?$.  |
| `locale` | string |  | Language version to read, e.g. en_US; defaults to the posting's own. Pattern: ^[a-z]{2,3}_[A-Z]{2}$.  |
| `career_site` | string |  | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and…  |

## Details

This API retrieves full job posting details from a SuccessFactors career site, including job titles, requisition IDs, schema.org microdata, employment types, apply links, and descriptions in text and HTML format. It requires either a direct posting URL or a combination of a career site domain and a job ID. You can also specify an optional locale code to retrieve translations of the job posting.

### Use cases

- Extracting full job descriptions and application links using URLs found on SuccessFactors career portals.
- Fetching structured posting attributes like valid-through dates and employment types using job IDs discovered via search.
- Retrieving localized job posting content in specific languages using locale parameters.
- Synchronizing internal recruitment databases with updated schema.org microdata from specific job postings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/successfactors/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `career_site` | string | No | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and optionsFacetsDD_* parameters, or a posting URL are fine). Requires job_id. |
| `job_id` | string | No | A search_jobs job_id. Requires career_site. Pattern: ^[0-9]{1,15}(-[a-z]{2,3}_[A-Z]{2})?$. |
| `locale` | string | No | Language version to read, e.g. en_US; defaults to the posting's own. Pattern: ^[a-z]{2,3}_[A-Z]{2}$. |
| `url` | string | No | A posting URL: https://{career site}/[site path/]job/{slug}/{id}/, where id is numeric (1425737233) or requisition id plus locale (141923-en_US). Alternative to career_site + job_id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8ba1c5dec1fadf1fce82d75f76b00e4be22046d10816ccea430b86d2e506a544",
      "capability": "jobs/get_job",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: url: pass a posting url, or career_site plus job_id",
        "status": 400
      },
      "feedbackRef": "aYKmDYPEmFe",
      "feedbackToken": "v1.WyI4YmExYzVkZWMxZmFkZjFmY2U4MmQ3NWY3NmIwMGU0YmUyMjA0NmQxMDgxNmNjZWE0MzBiODZkMmU1MDZhNTQ0Iiwic3VjY2Vzc2ZhY3RvcnMtY29tIiwiam9icy9nZXRfam9iIiwxNzk3MTY4MjE2XQ...",
      "provider": "successfactors-com",
      "providerRequestId": "5cba15aa-0898-4698-a1f2-98e8774cbaf2",
      "workflowRunId": "5cba15aa-0898-4698-a1f2-98e8774cbaf2"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List of response objects returned by the execution engine for the requested capability. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to the execution record. |
| `alexandria[].capability` | The specific operation executed, such as 'jobs/get_job'. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request failed, such as 'invalid_option'. |
| `alexandria[].error.message` | Human-readable explanation describing the validation failure or rejected parameters. |
| `alexandria[].error.status` | HTTP status code integer representing the error, such as 400. |
| `alexandria[].provider` | Identifier string for the integration target, such as 'successfactors-com'. |
| `alexandria[].workflowRunId` | UUID tracking the execution lifecycle of the workflow run. |

### Notes

- Requests require either a direct posting `url` (formatted as `https://{site}/[...]/job/{slug}/{id}/`) or both `career_site` and `job_id` together.
- When providing a `job_id`, use numeric IDs or IDs with locale suffixes matching the `^[0-9]{1,15}(-[a-z]{2,3}_[A-Z]{2})?$` pattern, which can be found via [successfactors/search-jobs](/apis/successfactors/search-jobs).
- Language variants can be selected by passing a standard locale code such as `en_US` matching the `^[a-z]{2,3}_[A-Z]{2}$` pattern.
- Data comes from SuccessFactors Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/successfactors/get-job.json`](../../../catalog/models/successfactors/get-job.json) · Store page: https://www.sandbase.ai/model/successfactors/get-job
