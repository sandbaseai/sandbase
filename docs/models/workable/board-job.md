# Workable Board Job API: pricing, parameters and code examples

`workable/board-job` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full text of a posting found with search.

## Pricing

- **$0.01 per call** (USD)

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

One posting on the public Workable job board by job id (UUID or the short id in the URL) or a pasted jobs.workable.com/view/ URL: full HTML description, requirements and benefits, company, location, department, timestamps and the external application link when the employer uses one.

### When to use

Full text of a posting found with search. For a posting on an employer's own careers page use employer_job.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/board-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "2863f30bc9cecee5b43f0ce0f61c06cb47e1c1bac93693960dac6d57966ec0fd",
      "capability": "jobs/board_job",
      "error": {
        "code": "missing_option",
        "message": "jobs/board_job requires one of id or url.",
        "status": 400
      },
      "feedbackRef": "acdkWEs75Jq",
      "feedbackToken": "v1.WyIyODYzZjMwYmM5Y2VjZWU1YjQzZjBjZTBmNjFjMDZjYjQ3ZTFjMWJhYzkzNjkzOTYwZGFjNmQ1Nzk2NmVjMGZkIiwid29ya2FibGUiLCJqb2JzL2JvYXJkX2pvYiIsMTc5NzE1MDYzM10._ak9G5-avv...",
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
Machine-readable: [`catalog/models/workable/board-job.json`](../../../catalog/models/workable/board-job.json) · Store page: https://www.sandbase.ai/model/workable/board-job
