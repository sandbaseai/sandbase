# Workable Employer Job API: pricing, parameters and code examples

`workable/employer-job` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full text, application link and application questions for a job listed by employer_jobs.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/employer-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/employer-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/employer-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `account` | string |  | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |
| `shortcode` | string |  | Ten-character shortcode from employer_jobs. Pattern: ^[A-Fa-f0-9]{10}$.  |

## Details

One posting on an employer's Workable careers page by account and shortcode, or a pasted apply.workable.com/<account>/j/<SHORTCODE>/ URL (application page included), apply.workable.com/j/<SHORTCODE> short link, or legacy <account>.workable.com/jobs/<id> link: full HTML description, requirements and benefits, locations, department, work type, publish date, posting and application URLs, and the application form's questions.

### When to use

Full text, application link and application questions for a job listed by employer_jobs. Read only: it never submits an application.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `shortcode` | string | No | Ten-character shortcode from employer_jobs. Pattern: ^[A-Fa-f0-9]{10}$. |
| `url` | string | No | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4287d1fd96f8ec16522fc8b898ec7b396aa55ac9fb5ed574079973bce035b598",
      "capability": "jobs/employer_job",
      "error": {
        "code": "missing_option",
        "message": "jobs/employer_job requires one of account or shortcode or url.",
        "status": 400
      },
      "feedbackRef": "ajlfSmAF6Ve",
      "feedbackToken": "v1.WyI0Mjg3ZDFmZDk2ZjhlYzE2NTIyZmM4Yjg5OGVjN2IzOTZhYTU1YWM5ZmI1ZWQ1NzQwNzk5NzNiY2UwMzViNTk4Iiwid29ya2FibGUiLCJqb2JzL2VtcGxveWVyX2pvYiIsMTc5NzE1MDYzNF0.mQ67y7...",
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
Machine-readable: [`catalog/models/workable/employer-job.json`](../../../catalog/models/workable/employer-job.json) · Store page: https://www.sandbase.ai/model/workable/employer-job
