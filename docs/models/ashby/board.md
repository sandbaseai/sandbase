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

Describe an employer's Ashby job board: organization identity, public website, timezone, indexing policy, board intro/outro text, logo URLs, and its team tree with the number of listed postings per team, from jobs.ashbyhq.com's non-user GraphQL (ApiOrganizationFromHostedJobsPageName + ApiJobBoardWithTeams).

### When to use

To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings with jobs. Team names here match the team/department filters of jobs.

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

### Notes

- Data comes from Ashby through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/board.json`](../../../catalog/models/ashby/board.json) · Store page: https://www.sandbase.ai/model/ashby/board
