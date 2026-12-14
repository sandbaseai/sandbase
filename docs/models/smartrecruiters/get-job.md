# SmartRecruiters Get Job API: pricing, parameters and code examples

`smartrecruiters/get-job` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

For a pasted posting URL in any SmartRecruiters shape (jobs.smartrecruiters.com/<company>/<id>-<slug>, /ni/<company>/<uuid>, /oneclick-ui/company/<company>/publication/<uuid>, www.smartrecruiters.com/<company>/<id>,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The SmartRecruiters Get Job API retrieves detailed information for a single job posting hosted on SmartRecruiters. It returns metadata including job title, company name, structured location, employment type, salary, apply links, and full description sections in both plain text and HTML. Requests accept either a full SmartRecruiters job URL or a company identifier paired with a posting ID or publication UUID.

### Use cases

- Extract full job descriptions and qualifications to populate internal job boards from pasted SmartRecruiters URLs.
- Fetch detailed requirements and workplace type for job postings discovered via search or list endpoints.
- Retrieve direct application links and publication IDs to redirect applicants into the SmartRecruiters candidate portal.
- Track posting updates and recruitment active dates for specific employer requisitions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://jobs.smartrecruiters.com/FeldcoFactoryDirect/89581892-outside-sales-representative-no-cold-calling"}'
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
  "apply_url": "https://jobs.smartrecruiters.com/oneclick-ui/company/FeldcoFactoryDirect/publication/691933bb-f655-450b-8c5e-a1e282798944?dcr_ci=FeldcoFactoryDirect",
  "company": "FeldcoFactoryDirect",
  "company_name": "Feldco Factory Direct",
  "date_posted": "2016-02-18T16:41:51.000Z",
  "details": [],
  "employment_type": "Full-time",
  "id": "89581892",
  "industry": "Construction",
  "job_ad_id": "cb49a325-5451-4fff-9866-b90b20ba99d5",
  "location": {
    "country": "United States",
    "formatted_address": "Evergreen Park, IL",
    "locality": "Evergreen Park",
    "postal_code": null,
    "region": "Illinois",
    "street_address": null,
    "workplace_type": "on_site"
  },
  "logo_url": "https://c.smartrecruiters.com/sr-company-logo-prod-aws-dc5/531737f1e4b072ac11a2859d/huge?r=s3-eu-central-1&_1408021629187",
  "observed_at_ms": 1797262430956,
  "publication_id": "691933bb-f655-450b-8c5e-a1e282798944",
  "reference": null,
  "salary": null,
  "sections": [
    {
      "heading": "Company Description",
      "html": "<p>Feldco is a leading home renewal company specializing in delighting our customers through our products: windows, siding, and doors.</p>",
      "key": "companyDescription",
      "text": "Feldco is a leading home renewal company specializing in delighting our customers through our products: windows, siding, and doors."
    }
  ],
  "source": "smartrecruiters.com",
  "title": "Outside Sales Representative - No Cold Calling",
  "updated_at": "2016-02-18T16:41:51.000Z",
  "url": "https://jobs.smartrecruiters.com/FeldcoFactoryDirect/89581892-outside-sales-representative-no-cold-calling"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numeric identifier for the job posting as a string. |
| `publication_id` | The UUID representing this specific publication of the job ad, used in apply and publication URLs. |
| `apply_url` | Direct URL pointing to the candidate application flow for this posting. |
| `date_posted` | The initial publication timestamp formatted as an ISO 8601 UTC string. |
| `location.workplace_type` | Classification of the working arrangement, such as 'on_site', 'remote', or 'hybrid'. |
| `location.formatted_address` | Human-readable summary of the posting's geographic location. |
| `sections[].heading` | The display title for a section of the job description, such as 'Job Description' or 'Qualifications'. |
| `sections[].html` | The formatted HTML content of the job description section. |
| `sections[].text` | The plain-text content of the job description section. |
| `salary` | The compensation details associated with the job posting, or null if not published. |

### Notes

- Requests must provide either a single `url` or both `company` and `job_id`; providing both input styles or neither will fail.
- Job identifiers can be discovered across an organization using [smartrecruiters/list-company-jobs](/apis/smartrecruiters/list-company-jobs) or [smartrecruiters/search-jobs](/apis/smartrecruiters/search-jobs).
- Supported `url` patterns include standard job postings, publication links (`/ni/` or `/oneclick-ui/`), and SmartRecruiters API URLs.
- Fields such as `salary`, `reference`, and detailed address properties will return `null` if the employer did not provide them.
- Data comes from SmartRecruiters and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/get-job.json`](../../../catalog/models/smartrecruiters/get-job.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/get-job
