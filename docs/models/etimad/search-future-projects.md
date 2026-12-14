# Etimad Tenders Search Future Projects API: pricing, parameters and code examples

`etimad/search-future-projects` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To see procurement an agency plans to tender, before a tender is published.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/search-future-projects"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/search-future-projects', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etimad/search-future-projects", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etimad/search-future-projects", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/etimad/search-future-projects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number.  |
| `query` | string |  | searchText keyword.  |
| `page_size` | number |  | Rows per page, 1-24 (the server caps every page at 24 rows).  |
| `agency_code` | string |  | Pattern: ^[0-9]{12}$.  |

## Details

This API retrieves pre-planned procurement projects published by public entities before formal tender release. Requests accept pagination parameters alongside optional filters for a 12-digit agency code and free-text search keywords. It returns a paginated list of anticipated projects with their scheduled timeline, duration, descriptions, and classifying categories.

### Use cases

- Tracking upcoming government procurement plans for specific agencies before tenders open for bidding.
- Forecasting industry demand based on pre-planned project classifications and scheduled quarters.
- Assessing anticipated contract durations and scopes to prepare supplier capabilities in advance.
- Monitoring early-stage procurement status transitions across public sector initiatives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/search-future-projects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency_code` | string | No | Pattern: ^[0-9]{12}$. |
| `page` | number | No | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number. |
| `page_size` | number | No | Rows per page, 1-24 (the server caps every page at 24 rows). |
| `query` | string | No | searchText keyword. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "observed_at_ms": 1797168222437,
  "page": 1,
  "page_size": 12,
  "projects": [
    {
      "agency_code": "018014000000",
      "agency_name": "أمارة منطقة المدينة المنورة",
      "duration_days": 31,
      "duration_months": 1,
      "duration_years": 0,
      "encrypted_preplanning_id": "6qPa1DWumsGG0KjPQhbCXA==",
      "inside_ksa": true,
      "inside_ksa_text": "داخل المملكة",
      "project_description": "توريد أدهزة حاسب آلي وطابعات",
      "project_name": "تأمين أجهزة حاسب آلي وطابعات",
      "project_nature": "توريد أدهزة حاسب آلي وطابعات",
      "project_types": [
        {
          "id": "902",
          "name": "تقنية المعلومات"
        }
      ],
      "status": "معتمد",
      "status_id": 3,
      "year": "2020",
      "year_quarter": "الربع الأول",
      "year_quarter_id": 1
    }
  ],
  "request_url": "https://tenders.etimad.sa/PrePlanning/PreplaningPagingForVisitorAsync?pageSize=12&pageNumber=1",
  "source_url": "https://tenders.etimad.sa/Preplanning/PrePlaningForVisitor",
  "total_count": 95779
}
```

### Response fields

| Field | Meaning |
|---|---|
| `projects[].agency_code` | The 12-digit numeric code identifying the publishing government entity. |
| `projects[].project_name` | Official title of the pre-planned procurement project. |
| `projects[].project_description` | Summary text describing the project's scope, requirements, or goods needed. |
| `projects[].duration_months` | Expected duration of the project expressed in whole months. |
| `projects[].year` | Four-digit calendar year in which the agency plans to tender the project. |
| `projects[].year_quarter_id` | Numeric identifier for the planned quarter of the year, such as 1 for the first quarter. |
| `projects[].project_types[].name` | Industry classification or category name for the project. |
| `total_count` | Total number of pre-planned projects matching the search criteria across all pages. |

### Notes

- Pagination is 1-based, and the server enforces an upper limit of 24 items per page via `page_size`.
- The `agency_code` filter requires an exact 12-digit numeric string.
- Pre-planned projects do not have standalone detail pages; the search result rows contain all available project metadata.
- To track procurements after they have been formally published, refer to [etimad/search-tenders](/apis/etimad/search-tenders).
- Data comes from Etimad Tenders and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-future-projects.json`](../../../catalog/models/etimad/search-future-projects.json) · Store page: https://www.sandbase.ai/model/etimad/search-future-projects
