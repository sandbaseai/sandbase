# Greenhouse Jobs API: pricing, parameters and code examples

`greenhouse/jobs` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here with a board token to enumerate every opening with id, title, location, requisition id, dates and the public job URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `page` | number |  | 1-based page over the (filtered) list; pass next_page back here.  |
| `keyword` | string |  | Case-insensitive substring matched against title and location by this program (the API has no filter). Whitespace-only is rejected.  |
| `per_page` | number |  | Items per page.  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

Returns all active job listings from an employer's Greenhouse board, including job IDs, titles, locations, requisition numbers, and public URLs. Requests require either a board token slug or a direct Greenhouse job board URL, with optional pagination and client-side keyword filtering.

### Use cases

- Enumerate all current openings for a specific company into an external job aggregator or internal tracking database.
- Monitor an employer's board for newly published positions by sorting and checking publication dates.
- Locate specific openings by filtering job titles and locations with keyword substrings.
- Collect job IDs and public URLs to retrieve complete job descriptions and application questions using downstream endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_token": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `keyword` | string | No | Case-insensitive substring matched against title and location by this program (the API has no filter). Whitespace-only is rejected. |
| `page` | number | No | 1-based page over the (filtered) list; pass next_page back here. |
| `per_page` | number | No | Items per page. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "count": 28,
  "items": [
    {
      "absolute_url": "https://job-boards.greenhouse.io/discord/jobs/8945798002",
      "application_deadline": null,
      "company_name": "Discord",
      "first_published": "2026-11-19T21:12:00-05:00",
      "id": 8945798002,
      "internal_job_id": 6585097002,
      "language": "en",
      "location": "Los Angeles Metropolitan Area or New York City Metropolitan Area",
      "metadata": [
        {
          "id": 4105571002,
          "name": "Featured on Website",
          "value": "",
          "value_type": "multi_select"
        }
      ],
      "requisition_id": "R-107498",
      "title": "Account Executive, Media & Entertainment",
      "updated_at": "2026-12-08T14:53:31-05:00"
    }
  ],
  "keyword": null,
  "matched": 28,
  "next_page": null,
  "observed_at_ms": 1797262238441,
  "page": 1,
  "per_page": 50,
  "source": "greenhouse.io",
  "source_url": "https://boards-api.greenhouse.io/v1/boards/discord/jobs",
  "total": 28,
  "total_pages": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `board_token` | The unique slug identifying the employer's Greenhouse board. |
| `items[].id` | The unique numeric identifier for the job post. |
| `items[].title` | The published job post title. |
| `items[].location` | The plain-text description of the job's office or geographical location. |
| `items[].absolute_url` | The direct public web URL for the job posting on Greenhouse. |
| `items[].requisition_id` | The internal reference code or requisition number assigned by the employer. |
| `items[].first_published` | The ISO 8601 timestamp with timezone offset indicating when the job was first published. |
| `items[].metadata[].name` | The label or field name for an employer-configured custom job metadata attribute. |
| `total` | The total number of job listings available before filtering. |
| `next_page` | The 1-based index of the next page of results, or null if on the final page. |

### Notes

- You must provide exactly one of `board_token` or `url` to identify the target employer board.
- Pagination is 1-based; pass the value of `next_page` into subsequent requests using the `page` parameter.
- Keyword filtering is applied case-insensitively across the `title` and `location` fields.
- To retrieve full job descriptions and application forms, query [greenhouse/job](/apis/greenhouse/job) with the specific job `id`, or use [greenhouse/search](/apis/greenhouse/search) for board-native department and office filtering.
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/jobs.json`](../../../catalog/models/greenhouse/jobs.json) · Store page: https://www.sandbase.ai/model/greenhouse/jobs
