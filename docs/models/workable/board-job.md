# Workable Board Job API: pricing, parameters and code examples

`workable/board-job` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full text of a posting found with search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This endpoint returns the full details of a single posting from the public Workable job board. Requests require either the job identifier (a UUID or the short alphanumeric slug from the job URL) or the full jobs.workable.com posting URL. The response includes the full HTML description, candidate requirements, benefits, workplace policy, and employer details.

### Use cases

- Displaying the full job description and requirements for a role discovered via [workable/search](/apis/workable/search).
- Extracting structured qualification criteria and benefit lists to analyze industry compensation trends.
- Checking whether a job directs applicants to an external ATS link via the linkout_url field.
- Verifying workplace arrangements such as on-site, hybrid, or remote policies for specific postings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/board-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "7ebead69-4c03-4994-9946-e8d193dda267"}'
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
  "benefits_html": "<h3>Why join Dawn Aerospace?</h3><ul><li>Help build high-performing teams in one of the world's most ambitious space companies.</li></ul><ul><li>Apply your s...",
  "company": {
    "id": "02b8ecbf-46d5-4891-b7d9-cf0860a24171",
    "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/509281/logo",
    "name": "Dawn Aerospace",
    "url": "https://jobs.workable.com/company/1kuSAhMjBptxb5WVbg9dBB/jobs-at-dawn-aerospace",
    "website": "http://www.dawnaerospace.com"
  },
  "created_at": "2026-12-12T22:22:16.814Z",
  "department": "Shared Services",
  "description_html": "<h3>Ready for a different challenge?</h3><p>At Dawn Aerospace, we're building high-performing teams to tackle some of the toughest challenges in aerospace. W...",
  "employment_type": "Full-time",
  "id": "7ebead69-4c03-4994-9946-e8d193dda267",
  "is_featured": true,
  "language": "en",
  "linkout_url": null,
  "location": {
    "city": "Christchurch",
    "country": "New Zealand",
    "region": "Canterbury Region"
  },
  "locations": [
    "Christchurch, Canterbury Region, New Zealand"
  ],
  "observed_at_ms": 1797262424795,
  "requirements_html": "<h3>What we're looking for</h3><p>We're particularly interested in people with qualifications in <strong>Clinical, Industrial or Organisational Psychology</s...",
  "source": "workable.com",
  "state": "published",
  "summary": "<h3>Ready for a different challenge?</h3><p>At Dawn Aerospace, we're building high-performing teams to tackle some of the toughest challenges in aerospace. W...",
  "terms_url": "https://www.workable.com/terms",
  "title": "Talent Acquisition Specialist",
  "updated_at": "2026-12-12T22:22:18.979Z",
  "url": "https://jobs.workable.com/view/gDKWqLabkK73jaBGhxweHH/talent-acquisition-specialist-in-christchurch-at-dawn-aerospace",
  "workplace": "on_site"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique identifier string for the job posting on the Workable board. |
| `title` | Job title as published by the employer. |
| `description_html` | Complete job overview and responsibilities formatted as an HTML string. |
| `requirements_html` | Candidate qualification and experience requirements formatted as an HTML string. |
| `benefits_html` | Compensation, perks, and benefits offered for the position formatted as an HTML string. |
| `company.name` | Display name of the hiring company. |
| `location.city` | City name where the role is primarily located. |
| `workplace` | Workplace arrangement type, such as 'on_site', 'remote', or 'hybrid'. |
| `linkout_url` | External application destination URL when the employer uses an outside ATS, or null if applications are handled on Workable. |
| `created_at` | Publication timestamp in ISO 8601 UTC format. |

### Notes

- Provide either `id` (an 8- to 64-character string matching `^[A-Za-z0-9-]{8,64}$`) or a valid `jobs.workable.com/view/` URL.
- For job postings published on an organization's standalone company careers page rather than the shared public board, use [workable/employer-job](/apis/workable/employer-job).
- `observed_at_ms` reports the Unix timestamp in milliseconds indicating when the record was observed.
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/board-job.json`](../../../catalog/models/workable/board-job.json) · Store page: https://www.sandbase.ai/model/workable/board-job
