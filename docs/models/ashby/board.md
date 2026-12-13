# Ashby Board API: pricing, parameters and code examples

`ashby/board` · data API · Ashby · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings with jobs.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/board"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ashby/board', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ashby/board", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ashby/board", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ashby/board` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings are ignored). Exactly one of board or url. Pattern: ^https?://.  |
| `board` | string |  | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+,…  |

## Details

The Ashby Board API retrieves metadata and organizational details for an employer's hosted Ashby job board. It returns organization identity, branding assets, board configuration, and the team structure with posting counts. Requests require providing either the board slug or the full Ashby job board URL.

### Use cases

- Verify that an Ashby board slug or URL is valid and active before making job listing queries.
- Retrieve an employer's official name, website, timezone, and branding logos.
- Map out an organization's department and team hierarchy along with active posting counts per team.
- Extract valid team names to use as filtering parameters when querying [ashby/jobs](/apis/ashby/jobs).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ashby/board" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]/%(?:2[067BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]/%(?:2[67BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])))?$. |
| `url` | string | No | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings are ignored). Exactly one of board or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4a29bfc49e17f41793eadf4a4e316df48a9460a435c166512268b12ade1c55c1",
      "capability": "jobs/board",
      "error": {
        "code": "missing_option",
        "message": "jobs/board requires one of board or url.",
        "status": 400
      },
      "feedbackRef": "aNzLeI3dbTC",
      "feedbackToken": "v1.WyI0YTI5YmZjNDllMTdmNDE3OTNlYWRmNGE0ZTMxNmRmNDhhOTQ2MGE0MzVjMTY2NTEyMjY4YjEyYWRlMWM1NWMxIiwiYXNoYnlocS1jb20iLCJqb2JzL2JvYXJkIiwxNzk3MTUwNTIzXQ.5-d3x55xfus...",
      "provider": "ashbyhq-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing the execution results and metadata for the requested capability. |
| `alexandria[].alexandriaId` | A unique internal string identifier for the processed request. |
| `alexandria[].capability` | The specific capability executed, represented as a string path such as jobs/board. |
| `alexandria[].error.code` | A machine-readable error code string identifying the failure reason when a request is invalid. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code integer representing the error, such as 400. |
| `alexandria[].provider` | The source platform identifier string, such as ashbyhq-com. |

### Notes

- You must provide exactly one of `board` (the slug, e.g., 'openai') or `url` (e.g., 'https://jobs.ashbyhq.com/openai'); omitting both returns a 400 error.
- The board slug is case-insensitive and can be URL-encoded for names containing spaces or special characters.
- Team names returned by this endpoint can be used directly as department and team filters when querying [ashby/jobs](/apis/ashby/jobs).
- Data comes from Ashby and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/board.json`](../../../catalog/models/ashby/board.json) · Store page: https://www.sandbase.ai/model/ashby/board
