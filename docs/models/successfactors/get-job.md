# SuccessFactors Jobs Get Job API: pricing, parameters and code examples

`successfactors/get-job` · data API · SAP SuccessFactors · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs job_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The SuccessFactors Jobs Get Job API retrieves detailed information for a single job posting hosted on an SAP SuccessFactors career site. It returns the job title, full description in both text and HTML formats, location, apply link, and custom-labeled fields. Requests accept either a direct posting URL or an employer's career site URL combined with a job ID.

### Use cases

- Extract structured job specifications and application links from pasted career site URLs.
- Fetch the full text and HTML job descriptions for postings discovered through [successfactors/search-jobs](/apis/successfactors/search-jobs).
- Monitor active job listings to verify closing dates and requisition details for specific employers.
- Collect localized job details by requesting specific language versions using locale codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/successfactors/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://jobs.fraunhofer.de/job/Chemnitz-Initiativbewerbung-administrative-Fachkr%C3%A4fte-09126/765197101/"}'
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
  "apply_url": "https://jobs.fraunhofer.de/talentcommunity/apply/765197101/?locale=de_DE",
  "attribution": "Source: the named employer's SAP SuccessFactors career site",
  "career_site": {
    "host": "jobs.fraunhofer.de",
    "url": "https://jobs.fraunhofer.de/"
  },
  "description_html": "<span class=\"rtltextaligneligible\" data-careersite-propertyid=\"description\" itemprop=\"description\" lang=\"de-DE\" xml:lang=\"de-DE\">\n                <span class...",
  "description_text": "Die besondere Stärke des Fraunhofer-Instituts für Elektronische Nanosysteme ENAS liegt in der Entwicklung von Smart Systems - sogenannten intelligenten Syste...",
  "employment_type": null,
  "fields": [
    {
      "key": "city",
      "label": "Ort",
      "value": "Chemnitz"
    }
  ],
  "hiring_organization": "Fraunhofer-Gesellschaft",
  "job_id": "765197101",
  "job_segments": [
    "Administrative Assistant"
  ],
  "layout": "classic",
  "locale": "de_DE",
  "location": "Chemnitz, DE, 09126",
  "observed_at_ms": 1797262568208,
  "posted_date": "2026-12-07",
  "posted_text": "07.12.2026",
  "requisition_id": null,
  "title": "Initiativbewerbung administrative Fachkräfte",
  "url": "https://jobs.fraunhofer.de/job/Chemnitz-Initiativbewerbung-administrative-Fachkr%C3%A4fte-09126/765197101/",
  "valid_through": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The official job title displayed on the posting. |
| `job_id` | The unique identifier for the job posting on the SuccessFactors site. |
| `apply_url` | Direct URL where an applicant can submit their application for this job. |
| `location` | The standardized location string of the position, including city, country code, and postal code. |
| `description_text` | The complete plain text content of the job description. |
| `description_html` | The raw HTML markup of the job description as rendered on the page. |
| `fields[]` | List of labeled key-value metadata items extracted from the job posting sidebar or header. |
| `fields[].label` | The localized display label for the field as shown on the web page. |
| `job_segments[]` | List of industry or functional categories assigned to the posting. |
| `posted_date` | The date the position was published, formatted as YYYY-MM-DD. |

### Notes

- You must supply either a full posting `url` or both `career_site` and `job_id` together.
- Job IDs retrieved via [successfactors/search-jobs](/apis/successfactors/search-jobs) can be passed directly into the `job_id` parameter.
- The `locale` parameter accepts standard language-country codes (such as `en_US` or `de_DE`) to retrieve localized versions of the posting.
- Data comes from SuccessFactors Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/successfactors/get-job.json`](../../../catalog/models/successfactors/get-job.json) · Store page: https://www.sandbase.ai/model/successfactors/get-job
