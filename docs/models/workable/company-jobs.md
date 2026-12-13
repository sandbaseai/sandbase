# Workable Company Jobs API: pricing, parameters and code examples

`workable/company-jobs` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL.

## Pricing

- **$0.01 per call** (USD)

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
| `cursor` | string |  | next_cursor from the previous page; send the same id or url with it.  |

## Details

One employer's profile on the public Workable job board and its published postings, by company id (the short id in jobs.workable.com/company/<id>/, or the account UUID search returns as company.id) or a pasted company URL: name, website, logo, about text, total posting count and 20 postings per page in the same shape as search items.

### When to use

List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL. Pass next_cursor back as cursor for the next page; use board_job for one posting's full text. For an employer's own careers page use employer_jobs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page; send the same id or url with it. |
| `id` | string | No | Short company id from jobs.workable.com/company/<id>/, or the account UUID search returns as company.id. Pattern: ^[A-Za-z0-9-]{8,64}$. |
| `url` | string | No | Pasted company page URL instead of id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "46d687510dcc0c422a4b02cef52b8ecc6eac9612f173251447edffa53a3fcc5a",
      "capability": "jobs/company_jobs",
      "error": {
        "code": "missing_option",
        "message": "jobs/company_jobs requires one of id or url.",
        "status": 400
      },
      "feedbackRef": "azOClyb29WP",
      "feedbackToken": "v1.WyI0NmQ2ODc1MTBkY2MwYzQyMmE0YjAyY2VmNTJiOGVjYzZlYWM5NjEyZjE3MzI1MTQ0N2VkZmZhNTNhM2ZjYzVhIiwid29ya2FibGUiLCJqb2JzL2NvbXBhbnlfam9icyIsMTc5NzE1MDYzM10.IkfM9e...",
      "provider": "workable"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Workable through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/company-jobs.json`](../../../catalog/models/workable/company-jobs.json) · Store page: https://www.sandbase.ai/model/workable/company-jobs
