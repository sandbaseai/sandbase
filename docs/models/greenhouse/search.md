# Greenhouse Search API: pricing, parameters and code examples

`greenhouse/search` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When you need Greenhouse's own keyword search or a department/office filter, or the department of each post.

## Pricing

- **$0.01 per call** (USD)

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

The Greenhouse Search API queries an employer's Greenhouse job board and returns a paginated list of up to 50 matching job postings along with department and office filter options. Requests require either a `board_token` or a direct board `url`, and can be filtered by keyword, department ID, and office ID. It executes server-side searches directly against standard Greenhouse boards or embedded board loaders.

### Use cases

- Search an employer's open roles by keyword using Greenhouse's native search engine.
- Filter a company's job listings by specific department or office location identifiers.
- Retrieve the available department and office filter facets configured on a specific job board.
- Paginate through matching openings on redirected or embedded job board sites.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "d290398349c6048b30becb1a4f766a0be4a0bd703d4d630b568bfce0f430f080",
      "capability": "jobs/search",
      "error": {
        "code": "missing_option",
        "message": "jobs/search requires one of board_token or url.",
        "status": 400
      },
      "feedbackRef": "afR9VTy_h0L",
      "feedbackToken": "v1.WyJkMjkwMzk4MzQ5YzYwNDhiMzBiZWNiMWE0Zjc2NmEwYmU0YTBiZDcwM2Q0ZDYzMGI1NjhiZmNlMGY0MzBmMDgwIiwiZ3JlZW5ob3VzZS1pbyIsImpvYnMvc2VhcmNoIiwxNzk3MTUwNTkwXQ.JqW2i_l...",
      "provider": "greenhouse-io"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution metadata, provider identifiers, and status details for the search query. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier assigned to the search execution. |
| `alexandria[].capability` | The specific capability invoked, indicating 'jobs/search'. |
| `alexandria[].error.code` | Machine-readable error string indicating why a request failed, such as 'missing_option'. |
| `alexandria[].error.message` | Human-readable explanation of the validation or processing failure. |
| `alexandria[].error.status` | HTTP status code associated with the error response, such as 400. |
| `alexandria[].feedbackRef` | Short alphanumeric reference code used for support and tracing. |
| `alexandria[].feedbackToken` | Signed token string containing trace metadata for the search operation. |
| `alexandria[].provider` | Identifier of the upstream integration provider, set to 'greenhouse-io'. |

### Notes

- Requests require exactly one identifier: either `board_token` (e.g., 'discord') or `url` pointing to a Greenhouse board domain (including EU variants).
- Pagination is 1-based and serves 50 postings per page; pass the page index to `page` to advance through results.
- Filtering values for `department_id` and `office_id` can be retrieved using [greenhouse/departments](/apis/greenhouse/departments) and [greenhouse/offices](/apis/greenhouse/offices).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/search.json`](../../../catalog/models/greenhouse/search.json) · Store page: https://www.sandbase.ai/model/greenhouse/search
