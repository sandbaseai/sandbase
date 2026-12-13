# Greenhouse Job API: pricing, parameters and code examples

`greenhouse/job` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When you have a job post id from jobs or search, or a pasted job page URL, and need the description, departments or application questions.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted job page URL https://job-boards.greenhouse.io/<token>/jobs/<id> (or boards.greenhouse.io, the embed job_app URL with for= and token=, or the .eu.greenhouse.io variants for EU-hosted boards such as…  |
| `job_id` | string |  | Job post id from jobs/search items[].id or the /jobs/<id> path. Pattern: ^[0-9]{1,20}$.  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

One job post from the public Job Board API (GET /v1/boards/<token>/jobs/<id>?questions=true&pay_transparency=true): title, location, departments, offices, custom fields, the full description as HTML and plain text, published pay ranges, and the application form's questions.

### When to use

When you have a job post id from jobs or search, or a pasted job page URL, and need the description, departments or application questions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `job_id` | string | No | Job post id from jobs/search items[].id or the /jobs/<id> path. Pattern: ^[0-9]{1,20}$. |
| `url` | string | No | A pasted job page URL https://job-boards.greenhouse.io/<token>/jobs/<id> (or boards.greenhouse.io, the embed job_app URL with for= and token=, or the .eu.greenhouse.io variants for EU-hosted boards such as https://job-boards.eu.greenhouse.io/<token>/jobs/<id>). Exactly one of url or board_token+job_id. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ffb7a327b0fc28c8344e998f79b58d41eb6e7ffe3652f8bef8e5ce4eb1902f36",
      "capability": "jobs/job",
      "error": {
        "code": "missing_option",
        "message": "jobs/job requires one of board_token or job_id or url.",
        "status": 400
      },
      "feedbackRef": "a8ZVZdE2XNa",
      "feedbackToken": "v1.WyJmZmI3YTMyN2IwZmMyOGM4MzQ0ZTk5OGY3OWI1OGQ0MWViNmU3ZmZlMzY1MmY4YmVmOGU1Y2U0ZWIxOTAyZjM2IiwiZ3JlZW5ob3VzZS1pbyIsImpvYnMvam9iIiwxNzk3MTUwNTg5XQ.VchKjTCRFlk...",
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
Machine-readable: [`catalog/models/greenhouse/job.json`](../../../catalog/models/greenhouse/job.json) · Store page: https://www.sandbase.ai/model/greenhouse/job
