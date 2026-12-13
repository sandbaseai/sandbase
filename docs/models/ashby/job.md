# Ashby Job API: pricing, parameters and code examples

`ashby/job` · data API · Ashby · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When you have a posting id from jobs (items[].id) or a pasted jobs.ashbyhq.com posting or /application URL and need the description, compensation details or the questions the application form asks.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ashby/job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ashby/job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ashby/job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ashby/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted posting URL https://jobs.ashbyhq.com/<board>/<job_id> or its /application form page (query strings are ignored; an /application URL turns on application_form). Exactly one of url or board+job_id. Pattern:…  |
| `board` | string |  | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+,…  |
| `job_id` | string |  | Posting UUID from jobs items[].id or the /<board>/<job_id> path. Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$.  |
| `application_form` | boolean |  | Also return the application form's questions (one more request). Defaults to true for a pasted /application URL, false otherwise.  |

## Details

This API retrieves detailed data for a specific Ashby job posting, including job descriptions in HTML and plain text, compensation tiers, schema.org metadata, and application deadlines. It can also fetch structured application form questions when configured. Requests require either a direct posting URL or a combination of the board slug and posting UUID.

### Use cases

- Extract full HTML job descriptions and structured compensation tiers for posting pages.
- Retrieve the exact questions, question types, and required fields from an application form.
- Parse structured schema.org JobPosting salary and location requirements for automated indexing.
- Verify application deadlines and workplace policies directly from a pasted Ashby URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ashby/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_form` | boolean | No | Also return the application form's questions (one more request). Defaults to true for a pasted /application URL, false otherwise. |
| `board` | string | No | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]/%(?:2[067BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]/%(?:2[67BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])))?$. |
| `job_id` | string | No | Posting UUID from jobs items[].id or the /<board>/<job_id> path. Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$. |
| `url` | string | No | A pasted posting URL https://jobs.ashbyhq.com/<board>/<job_id> or its /application form page (query strings are ignored; an /application URL turns on application_form). Exactly one of url or board+job_id. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "abccaa2b268537749a7871d81631f4a41ce65e4cd655a113f87c2284918f2bac",
      "capability": "jobs/job",
      "error": {
        "code": "missing_option",
        "message": "jobs/job requires one of board or job_id or url.",
        "status": 400
      },
      "feedbackRef": "aJDrnorbBbz",
      "feedbackToken": "v1.WyJhYmNjYWEyYjI2ODUzNzc0OWE3ODcxZDgxNjMxZjRhNDFjZTY1ZTRjZDY1NWExMTNmODdjMjI4NDkxOGYyYmFjIiwiYXNoYnlocS1jb20iLCJqb2JzL2pvYiIsMTc5NzE1MDUyM10.vdmipUiw5CkSOb...",
      "provider": "ashbyhq-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the execution results or error details for the requested operation. |
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The specific service capability executed, such as 'jobs/job'. |
| `alexandria[].error.code` | Machine-readable error identifier indicating why the request failed. |
| `alexandria[].error.message` | Human-readable explanation describing the parameter requirement or failure cause. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for bad requests. |
| `alexandria[].provider` | Identifier of the platform target handled by the endpoint, such as 'ashbyhq-com'. |

### Notes

- You must supply either `url` or both `board` and `job_id`; job IDs can be discovered using [ashby/jobs](/apis/ashby/jobs).
- The `job_id` parameter must strictly match a standard 36-character UUID format.
- Passing a URL ending in `/application` automatically sets `application_form` to true to return the form questions.
- Company board slugs can be verified against [ashby/board](/apis/ashby/board).
- Data comes from Ashby and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/job.json`](../../../catalog/models/ashby/job.json) · Store page: https://www.sandbase.ai/model/ashby/job
