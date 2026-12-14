# Workday Jobs Get Job API: pricing, parameters and code examples

`workday-jobs/get-job` · data API · Workday · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

With a pasted Workday posting URL, or career_site plus an external_path from search_jobs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves detailed information for a single Workday job posting, including the job title, full descriptions in plain text and HTML, requisition IDs, locations, and application links. Requests require either a direct Workday posting URL or a combination of a Workday career site URL and an external job path.

### Use cases

- Extract full job descriptions and requirement HTML from known Workday job listings.
- Retrieve application links and requisition IDs to index postings in an applicant tracking system.
- Verify whether a specific Workday position is still open and accepting applications.
- Parse structured location, country, and employment type data from a shared job posting URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workday-jobs/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://ghr.wd1.myworkdayjobs.com/Lateral-US/job/Mercer-Island/Financial-Solutions-Advisor-Stage-II---Registration-Candidate--Evergreen-_24043384"}'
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
  "additional_locations": [],
  "apply_url": "https://ghr.wd1.myworkdayjobs.com/Lateral-US/job/Mercer-Island/Financial-Solutions-Advisor-Stage-II---Registration-Candidate--Evergreen-_24043384/apply",
  "attribution": "Source: the named employer's Workday career site",
  "can_apply": true,
  "career_site": {
    "host": "ghr.wd1.myworkdayjobs.com",
    "instance": "wd1",
    "site": "Lateral-US",
    "tenant": "ghr",
    "url": "https://ghr.wd1.myworkdayjobs.com/Lateral-US"
  },
  "country": {
    "alpha2_code": "US",
    "name": "United States of America"
  },
  "description_html": "<p style=\"text-align:left\"><b>Job Description:</b></p><p style=\"text-align:inherit\"></p><p style=\"text-align:inherit\"></p><p>At Bank of America, we are guide...",
  "description_text": "Job Description:\nAt Bank of America, we are guided by a common purpose to help make financial lives better through the power of every connection. Responsible...",
  "external_path": "/job/Mercer-Island/Financial-Solutions-Advisor-Stage-II---Registration-Candidate--Evergreen-_24043384",
  "hiring_organization": "13-5674085 Merrill Lynch, Pierce, Fenner & Smith Inc",
  "job_posting_id": "Financial-Solutions-Advisor-Stage-II---Registration-Candidate--Evergreen-_24043384",
  "location": "Mercer Island",
  "observed_at_ms": 1797239541253,
  "posted_date": "2024-10-21",
  "posted_on_text": "Posted 30+ Days Ago",
  "posting_end_date": null,
  "remote_type": null,
  "requisition_id": "24043384",
  "time_left_to_apply": null,
  "time_type": "Full time",
  "title": "Financial Solutions Advisor Stage II - Registration Candidate (Evergreen)",
  "url": "https://ghr.wd1.myworkdayjobs.com/Lateral-US/job/Mercer-Island/Financial-Solutions-Advisor-Stage-II---Registration-Candidate--Evergreen-_24043384"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The official title of the job opening. |
| `requisition_id` | The unique internal tracking identifier assigned to the posting by the employer. |
| `apply_url` | The direct URL to access and submit the job application. |
| `can_apply` | A boolean indicating whether the posting is actively open and accepting new applications. |
| `description_text` | The complete job posting text with formatting removed. |
| `description_html` | The full job description preserving original HTML tags and styling. |
| `posted_date` | The original date the job was published, formatted as YYYY-MM-DD. |
| `country.alpha2_code` | The two-letter ISO country code for the primary job location. |
| `time_type` | The employment schedule type, such as 'Full time' or 'Part time'. |
| `career_site.tenant` | The Workday organization or customer tenant identifier extracted from the career site domain. |

### Notes

- You can identify the target posting using either the full 'url' parameter or by passing 'career_site' alongside 'external_path'.
- Accepted career site URLs include standard myworkdayjobs.com and myworkdaysite.com formats across various subdomains and locales.
- Optional attributes such as 'posting_end_date', 'remote_type', and 'time_left_to_apply' return null if not configured by the employer.
- Data comes from Workday Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workday-jobs/get-job.json`](../../../catalog/models/workday-jobs/get-job.json) · Store page: https://www.sandbase.ai/model/workday-jobs/get-job
