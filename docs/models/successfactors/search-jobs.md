# SuccessFactors Jobs Search Jobs API: pricing, parameters and code examples

`successfactors/search-jobs` · data API · SAP SuccessFactors · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here with any career-site URL running on SAP SuccessFactors / jobs2web (rmkcdn.successfactors.com assets, /job/{slug}/{id}/ posting URLs).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "successfactors/search-jobs", "career_site": "https://jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('successfactors/search-jobs', {'career_site': 'https://jobs'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("successfactors/search-jobs", {
  "career_site": "https://jobs"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "successfactors/search-jobs", sandbase.Params{
	"career_site": "https://jobs",
})
```

Same call via the path form: `POST /v1/api/successfactors/search-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Keyword search (the site's q). Omit to list everything; when omitted a pasted URL's q applies.  |
| `locale` | string |  | Site language as the platform names it, e.g. de_DE or en_US; defaults to the site's default. Pattern: ^[a-z]{2,3}_[A-Z]{2}$.  |
| `offset` | number |  | Result offset (the site's startrow): 0 for the first page, then the previous page's next_offset.  |
| `filters` | array |  | Facet filters, ANDed: each {field, value} uses a `field` from a previous search_jobs `facets`. Values are what the site stores, not the label shown: ISO 3166-1 alpha-2 codes for country (DE), language codes for lang…  |
| `location` | string |  | Free-text location search (the site's locationsearch), e.g. Berlin. When omitted a pasted URL's locationsearch applies.  |
| `career_site` | string | yes | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and…  |

## Details

The SuccessFactors Jobs Search Jobs API searches open job postings from SAP SuccessFactors career sites by query, location, and facet filters. It returns a page of matching job listings along with metadata such as job IDs, locations, posted dates, and site-specific facets. The request requires a valid career site URL, with optional parameters for pagination offset, search terms, and locale.

### Use cases

- Discover open job listings and collect job IDs from an employer's SAP SuccessFactors career site.
- Retrieve site-specific facet values such as department, country codes, or languages to configure refined searches.
- Track newly posted jobs by querying specific company career domains on a scheduled basis.
- Find matching position URLs to fetch full job descriptions with the [successfactors/get-job](/apis/successfactors/get-job) API.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/successfactors/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"career_site": "https://jobs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `career_site` | string | Yes | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and optionsFacetsDD_* parameters, or a posting URL are fine). |
| `filters` | array<string> | No | Facet filters, ANDed: each {field, value} uses a `field` from a previous search_jobs `facets`. Values are what the site stores, not the label shown: ISO 3166-1 alpha-2 codes for country (DE), language codes for lang (en, de), and the displayed text for other fields (exact match; a value the site doesn't know returns no results). When omitted, optionsFacetsDD_* parameters of a pasted search URL apply. Not available on sitemap-backed sites. |
| `locale` | string | No | Site language as the platform names it, e.g. de_DE or en_US; defaults to the site's default. Pattern: ^[a-z]{2,3}_[A-Z]{2}$. |
| `location` | string | No | Free-text location search (the site's locationsearch), e.g. Berlin. When omitted a pasted URL's locationsearch applies. |
| `offset` | number | No | Result offset (the site's startrow): 0 for the first page, then the previous page's next_offset. |
| `query` | string | No | Keyword search (the site's q). Omit to list everything; when omitted a pasted URL's q applies. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3f4a7f8e1b4b215ccb94b563772f08d9c584b779503b7e671df3264c45ec9588",
      "capability": "jobs/search_jobs",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: career_site: `jobs` is not a valid public hostname",
        "status": 400
      },
      "feedbackRef": "a34PdWgDyV4",
      "feedbackToken": "v1.WyIzZjRhN2Y4ZTFiNGIyMTVjY2I5NGI1NjM3NzJmMDhkOWM1ODRiNzc5NTAzYjdlNjcxZGYzMjY0YzQ1ZWM5NTg4Iiwic3VjY2Vzc2ZhY3RvcnMtY29tIiwiam9icy9zZWFyY2hfam9icyIsMTc5NzE2OD...",
      "provider": "successfactors-com",
      "providerRequestId": "512a0163-20c7-429c-af9d-91135511bbde",
      "workflowRunId": "512a0163-20c7-429c-af9d-91135511bbde"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of execution result objects for the requested search capability. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the search request. |
| `alexandria[].capability` | The specific capability invoked, such as 'jobs/search_jobs'. |
| `alexandria[].error.code` | Machine-readable error classification string returned when input validation fails. |
| `alexandria[].error.message` | Plain-text explanation describing why the provided input was rejected. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].feedbackToken` | Encoded security token associated with this execution for telemetry and feedback. |
| `alexandria[].provider` | Identifier of the service provider that processes the target career site. |
| `alexandria[].workflowRunId` | UUID representing the individual workflow run for the execution. |

### Notes

- The `career_site` parameter must be a fully qualified URL on a valid public domain, such as 'https://careers.ey.com/'.
- Pagination is handled using the `offset` parameter, which accepts 0 for the first page and increments based on the previous page's `next_offset`.
- Filter values must match internal site values rather than display labels (for example, ISO 3166-1 alpha-2 codes like 'DE' for countries).
- Once candidate postings are found, pass the job URL or site domain and job ID to [successfactors/get-job](/apis/successfactors/get-job) to fetch the full posting description.
- Data comes from SuccessFactors Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/successfactors/search-jobs.json`](../../../catalog/models/successfactors/search-jobs.json) · Store page: https://www.sandbase.ai/model/successfactors/search-jobs
