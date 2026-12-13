# Greenhouse Departments API: pricing, parameters and code examples

`greenhouse/departments` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To discover department ids for search or to see how openings spread across departments.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/departments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/departments', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/departments", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/departments", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/departments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |
| `include_jobs` | boolean |  | Include each department's open posts (id, title, location, url). Default false keeps the result small.  |

## Details

The departments of an employer's Greenhouse board from the public Job Board API (GET /v1/boards/<token>/departments): id, name, hierarchy and the number of open posts in each, optionally with the posts themselves.

### When to use

To discover department ids for search or to see how openings spread across departments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/departments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `include_jobs` | boolean | No | Include each department's open posts (id, title, location, url). Default false keeps the result small. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6ba67833f3bdf6d97de8e7f5cd5d7e168108d569bad2fbdc175e0cd99b9072da",
      "capability": "jobs/departments",
      "error": {
        "code": "missing_option",
        "message": "jobs/departments requires one of board_token or url.",
        "status": 400
      },
      "feedbackRef": "atXRQQnz3cU",
      "feedbackToken": "v1.WyI2YmE2NzgzM2YzYmRmNmQ5N2RlOGU3ZjVjZDVkN2UxNjgxMDhkNTY5YmFkMmZiZGMxNzVlMGNkOTliOTA3MmRhIiwiZ3JlZW5ob3VzZS1pbyIsImpvYnMvZGVwYXJ0bWVudHMiLDE3OTcxNTA1ODld.3...",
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
Machine-readable: [`catalog/models/greenhouse/departments.json`](../../../catalog/models/greenhouse/departments.json) · Store page: https://www.sandbase.ai/model/greenhouse/departments
