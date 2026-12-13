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

One page (50 posts) of an employer's Greenhouse board filtered server-side by keyword, department and office through the job-boards.greenhouse.io board loader, with the board's department and office filter options. Boards configured to redirect job-boards.greenhouse.io to the employer's own site (e.g. figma, stripe) are served through the board's embed loader; their posts' absolute_url is the employer's job page as the board publishes it.

### When to use

When you need Greenhouse's own keyword search or a department/office filter, or the department of each post. Ids for department_id and office_id come from this function's departments/offices lists or from the departments and offices functions.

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

### Notes

- Data comes from Greenhouse through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/search.json`](../../../catalog/models/greenhouse/search.json) · Store page: https://www.sandbase.ai/model/greenhouse/search
