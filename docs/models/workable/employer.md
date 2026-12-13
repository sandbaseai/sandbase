# Workable Employer API: pricing, parameters and code examples

`workable/employer` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/employer", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/employer", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/employer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `account` | string |  | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |

## Details

One employer's Workable careers page summary by account slug, careers URL or apply.workable.com/api/v1/widget/accounts/<account> URL: name, about text, published job count, and the departments, locations, work types and workplaces its careers page offers as filters.

### When to use

Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `url` | string | No | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "5f2ca12bbf57bcbc3bb1e7b31cdd69d83eb41cace7cea1be1c949e51f4cc63fa",
      "capability": "jobs/employer",
      "error": {
        "code": "missing_option",
        "message": "jobs/employer requires one of account or url.",
        "status": 400
      },
      "feedbackRef": "a4XASOlrts0",
      "feedbackToken": "v1.WyI1ZjJjYTEyYmJmNTdiY2JjM2JiMWU3YjMxY2RkNjlkODNlYjQxY2FjZTdjZWExYmUxYzk0OWU1MWY0Y2M2M2ZhIiwid29ya2FibGUiLCJqb2JzL2VtcGxveWVyIiwxNzk3MTUwNjM0XQ.ORQPSuNePMJ...",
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
Machine-readable: [`catalog/models/workable/employer.json`](../../../catalog/models/workable/employer.json) · Store page: https://www.sandbase.ai/model/workable/employer
