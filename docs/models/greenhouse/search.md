# Greenhouse Search API: pricing, parameters and code examples

`greenhouse/search` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When you need Greenhouse's own keyword search or a department/office filter, or the department of each post.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `page` | number |  | 1-based page of 50; pass next_page back here.  |
| `keyword` | string |  | Keyword passed to the board's search box (server-side).  |
| `office_id` | string |  | Office id (offices[]= filter). Pattern: ^[0-9]{1,20}$.  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |
| `department_id` | string |  | Department id (departments[]= filter). Pattern: ^[0-9]{1,20}$.  |

## Details

Returns a paginated list of up to 50 job postings from an employer's Greenhouse job board, along with available department and office filter options. It requires either a company board token or a Greenhouse board URL, and accepts optional filters for keywords, department IDs, and office IDs.

### Use cases

- Search an employer's open roles by title or keyword using Greenhouse's server-side search.
- Filter a company's job listings down to specific office locations or department IDs.
- Retrieve the department metadata and organizational path for each active job posting.
- Extract available department and office taxonomy lists directly from a target job board.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_token": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `department_id` | string | No | Department id (departments[]= filter). Pattern: ^[0-9]{1,20}$. |
| `keyword` | string | No | Keyword passed to the board's search box (server-side). |
| `office_id` | string | No | Office id (offices[]= filter). Pattern: ^[0-9]{1,20}$. |
| `page` | number | No | 1-based page of 50; pass next_page back here. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "board_name": "Discord",
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "count": 28,
  "department_id": null,
  "departments": [
    {
      "id": 4074069002,
      "name": "Accounting"
    }
  ],
  "items": [
    {
      "absolute_url": "https://job-boards.greenhouse.io/discord/jobs/8942144002",
      "department": {
        "id": 4022531002,
        "name": "Data Science & Engineering",
        "path": [
          "D3"
        ]
      },
      "id": 8942144002,
      "internal_job_id": 6583240002,
      "is_featured": false,
      "location": "San Francisco Bay Area",
      "published_at": "2026-11-25T20:13:44-05:00",
      "requisition_id": "R-107497",
      "title": "Data Engineer",
      "updated_at": "2026-12-13T23:18:21-05:00"
    }
  ],
  "keyword": null,
  "next_page": null,
  "observed_at_ms": 1797262243012,
  "office_id": null,
  "offices": [
    {
      "id": 4145856002,
      "name": "International (Entity)",
      "parent_id": null
    }
  ],
  "page": 1,
  "source": "greenhouse.io",
  "source_url": "https://job-boards.greenhouse.io/discord?_data=routes%2F%24url_token",
  "total": 28,
  "total_pages": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of job postings returned in the current response page. |
| `departments[]` | List of available department filter options containing their numeric ID and display name. |
| `offices[]` | List of available office location filter options including their ID, name, and optional parent ID. |
| `items[].id` | The unique numeric identifier for the job posting on Greenhouse. |
| `items[].title` | The official job title for the posting. |
| `items[].absolute_url` | The direct URL to view or apply to the job posting. |
| `items[].department.name` | The name of the department assigned to the job posting. |
| `items[].location` | The location string assigned to the role, such as a city or metropolitan area. |
| `items[].published_at` | The ISO 8601 timestamp with timezone offset indicating when the posting was published. |
| `next_page` | The integer page number to pass in subsequent requests for the next 50 items, or null if on the last page. |

### Notes

- Provide exactly one of `board_token` or `url` to identify the target employer board.
- Pagination delivers up to 50 results per page; pass the returned `next_page` value into `page` to advance.
- Filter IDs for `department_id` and `office_id` can be retrieved from this endpoint's returned filter lists or from [greenhouse/departments](/apis/greenhouse/departments) and [greenhouse/offices](/apis/greenhouse/offices).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/search.json`](../../../catalog/models/greenhouse/search.json) · Store page: https://www.sandbase.ai/model/greenhouse/search
