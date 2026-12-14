# Workable Company Jobs API: pricing, parameters and code examples

`workable/company-jobs` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns profile details and active job postings for a specific employer on the Workable public job board. It requires either the company's identifier (short ID or UUID) or its public company page URL. Responses include company metadata, a paginated list of up to 20 postings per request, and the total posting count.

### Use cases

- Monitor all active job openings for a specific company found via search.
- Import an employer's company profile and current listings by providing their Workable directory URL.
- Track hiring volume and department growth trends for a targeted organization.
- Extract basic job metadata across multiple pages to feed into an automated pipeline for detailed posting extraction.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "02b8ecbf-46d5-4891-b7d9-cf0860a24171"}'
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
  "company": {
    "description_html": "<p>From Earth to Space. From Space to everywhere else.</p>",
    "id": "02b8ecbf-46d5-4891-b7d9-cf0860a24171",
    "is_hidden": false,
    "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/509281/logo",
    "name": "Dawn Aerospace",
    "summary": "From Earth to Space. From Space to everywhere else",
    "url": "https://jobs.workable.com/company/1kuSAhMjBptxb5WVbg9dBB/jobs-at-dawn-aerospace",
    "website": "http://www.dawnaerospace.com"
  },
  "items": [
    {
      "company": {
        "id": "02b8ecbf-46d5-4891-b7d9-cf0860a24171",
        "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/509281/logo",
        "name": "Dawn Aerospace",
        "url": "https://jobs.workable.com/company/1kuSAhMjBptxb5WVbg9dBB/jobs-at-dawn-aerospace",
        "website": "http://www.dawnaerospace.com"
      },
      "created_at": "2026-12-12T22:22:18.979Z",
      "employment_type": "Full-time",
      "id": "7ebead69-4c03-4994-9946-e8d193dda267",
      "is_featured": true,
      "language": "en",
      "location": {
        "city": "Christchurch",
        "country": "New Zealand",
        "region": "Canterbury Region"
      },
      "locations": [
        "Christchurch, Canterbury Region, New Zealand"
      ],
      "state": "published",
      "title": "Talent Acquisition Specialist",
      "updated_at": "2026-12-12T22:22:18.979Z",
      "url": "https://jobs.workable.com/view/gDKWqLabkK73jaBGhxweHH/talent-acquisition-specialist-in-christchurch-at-dawn-aerospace",
      "workplace": "on_site"
    }
  ],
  "next_cursor": "eyJzZWFyY2hBdCI6IjIwMjYtMTItMTRUMTU6NTk6NTkuOTk5WiIsIm9mZnNldCI6WzAuOTE5NjgwMjQsMCwxNzk1MzgwMjI2OTY3LCI3MTUwMDAzOS03ZTIxLTQ3YTQtYjM5Yy1lNmZkODk5OWI1OGUiXX0=",
  "observed_at_ms": 1797262432175,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "total": 26
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company.id` | The account UUID identifying the employer. |
| `company.name` | The legal or display name of the employer. |
| `company.website` | The URL of the company's official website. |
| `items[].id` | The UUID identifying the individual job listing. |
| `items[].title` | The job posting title. |
| `items[].employment_type` | The nature of the employment arrangement, such as Full-time. |
| `items[].workplace` | The work arrangement type, such as on_site or remote. |
| `items[].location.country` | The country where the position is based. |
| `total` | The total number of active public postings available for this employer. |
| `next_cursor` | The opaque string token used to fetch the next page of results. |

### Notes

- Supply either `id` (an 8 to 64 character short ID or UUID) or a full `url`; do not combine differing company references.
- Pagination uses `cursor`; pass the `next_cursor` value along with the original `id` or `url` to retrieve the next 20 listings.
- To read the complete text and application requirements of an individual listing, pass `items[].id` to [workable/board-job](/apis/workable/board-job).
- For positions hosted directly on an organization's custom careers subdomain rather than the public board, use [workable/employer-jobs](/apis/workable/employer-jobs).
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/company-jobs.json`](../../../catalog/models/workable/company-jobs.json) · Store page: https://www.sandbase.ai/model/workable/company-jobs
