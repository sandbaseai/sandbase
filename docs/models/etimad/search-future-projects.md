# Etimad Tenders Search Future Projects API: pricing, parameters and code examples

`etimad/search-future-projects` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To see procurement an agency plans to tender, before a tender is published.

## Pricing

- **$0.01 per call** (USD)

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

Future tender projects (pre-planning) that agencies post for visitors (PreplaningPagingForVisitorAsync): free-text and agency filters with paging. Rows carry the project name, nature, description, agency, status, planning year/quarter, duration and project types. No public detail page exists.

### When to use

To see procurement an agency plans to tender, before a tender is published.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 6,
  "observed_at_ms": 1791131893273,
  "page": 1,
  "page_size": 6,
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
  "request_url": "https://tenders.etimad.sa/PrePlanning/PreplaningPagingForVisitorAsync?searchText=%D8%AD%D8%A7%D8%B3%D8%A8&AgencyCode=018014000000&pageSize=6&pageNumber=1",
  "source_url": "https://tenders.etimad.sa/Preplanning/PrePlaningForVisitor",
  "total_count": 81
}
```

### Notes

- Data comes from Etimad Tenders through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-future-projects.json`](../../../catalog/models/etimad/search-future-projects.json) · Store page: https://www.sandbase.ai/model/etimad/search-future-projects
