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

All open job posts on an employer's Greenhouse board from the public Job Board API (GET /v1/boards/<token>/jobs, unpaginated upstream), served in pages of per_page with an optional case-insensitive keyword filter over title and location applied by this program.

### When to use

Start here with a board token to enumerate every opening with id, title, location, requisition id, dates and the public job URL. Pass next_page back as page. Use search for the board's own server-side keyword, department and office filters, and job for descriptions and application questions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "count": 5,
  "items": [
    {
      "absolute_url": "https://job-boards.greenhouse.io/discord/jobs/8806482002",
      "application_deadline": null,
      "company_name": "Discord",
      "first_published": "2026-09-15T12:52:11-04:00",
      "id": 8806482002,
      "internal_job_id": 6524134002,
      "language": "en",
      "location": "San Francisco Bay Area",
      "metadata": [
        {
          "id": 4105571002,
          "name": "Featured on Website",
          "value": "",
          "value_type": "multi_select"
        }
      ],
      "requisition_id": "R-107406",
      "title": "Commercial Policy Lead",
      "updated_at": "2026-09-15T12:52:11-04:00"
    }
  ],
  "keyword": null,
  "matched": 47,
  "next_page": 2,
  "observed_at_ms": 1789866015936,
  "page": 1,
  "per_page": 5,
  "source": "greenhouse.io",
  "source_url": "https://boards-api.greenhouse.io/v1/boards/discord/jobs",
  "total": 47,
  "total_pages": 10
}
```

### Notes

- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/jobs.json`](../../../catalog/models/greenhouse/jobs.json) · Store page: https://www.sandbase.ai/model/greenhouse/jobs
