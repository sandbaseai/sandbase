# Ashby Jobs API: pricing, parameters and code examples

`ashby/jobs` · data API · Ashby · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here with a board slug to enumerate openings.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ashby/jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ashby/jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ashby/jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ashby/jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings such as includeCompensation=true are ignored). Exactly one of board or…  |
| `page` | number |  | 1-based page over the (filtered) list; pass next_page back here.  |
| `team` | string |  | Exact team name, case-insensitive (e.g. EMEA Engineering); team names come from board.  |
| `board` | string |  | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+,…  |
| `remote` | boolean |  | Keep only postings flagged remote (true) or not remote (false).  |
| `keyword` | string |  | Case-insensitive substring matched against the title by this program (the API has no filter). Whitespace-only is rejected.  |
| `location` | string |  | Case-insensitive substring matched against the primary location, every secondary location and their postal-address fragments (e.g. Canada, Remote - US).  |
| `per_page` | number |  | Items per page; up to 1000, so one call can return a whole board.  |
| `department` | string |  | Exact department name, case-insensitive (e.g. Engineering).  |
| `workplace_type` | string |  | Ashby workplace type, case-insensitive: Remote, Hybrid or OnSite.  |
| `employment_type` | string |  | Ashby employment type, case-insensitive: FullTime, PartTime, Intern, Contract or Temporary.  |

## Details

Every listed posting on an employer's Ashby board from the public Posting API (GET api.ashbyhq.com/posting-api/job-board/<board>?includeCompensation=true, unpaginated upstream), served in pages of per_page with optional case-insensitive filters (keyword over title, department, team, location, employment_type, workplace_type, remote) applied by this program. Each item carries the primary and secondary locations with their postal-address fragments, publish date, job and apply URLs, and the employer's published compensation (tiers with numeric salary components). Descriptions are left to job.

### When to use

Start here with a board slug to enumerate openings. Pass next_page back as page. Use job for the description, compensation philosophy and deadline of one posting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ashby/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]/%(?:2[067BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]/%(?:2[67BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])))?$. |
| `department` | string | No | Exact department name, case-insensitive (e.g. Engineering). |
| `employment_type` | string | No | Ashby employment type, case-insensitive: FullTime, PartTime, Intern, Contract or Temporary. |
| `keyword` | string | No | Case-insensitive substring matched against the title by this program (the API has no filter). Whitespace-only is rejected. |
| `location` | string | No | Case-insensitive substring matched against the primary location, every secondary location and their postal-address fragments (e.g. Canada, Remote - US). |
| `page` | number | No | 1-based page over the (filtered) list; pass next_page back here. |
| `per_page` | number | No | Items per page; up to 1000, so one call can return a whole board. |
| `remote` | boolean | No | Keep only postings flagged remote (true) or not remote (false). |
| `team` | string | No | Exact team name, case-insensitive (e.g. EMEA Engineering); team names come from board. |
| `url` | string | No | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings such as includeCompensation=true are ignored). Exactly one of board or url. Pattern: ^https?://. |
| `workplace_type` | string | No | Ashby workplace type, case-insensitive: Remote, Hybrid or OnSite. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "9768cbe36ca6e65e9d2ecc25b91f404f437be83ec0fdc171fec8d5ca3d106947",
      "capability": "jobs/jobs",
      "error": {
        "code": "missing_option",
        "message": "jobs/jobs requires one of board or url.",
        "status": 400
      },
      "feedbackRef": "aPyUjd6pHPT",
      "feedbackToken": "v1.WyI5NzY4Y2JlMzZjYTZlNjVlOWQyZWNjMjViOTFmNDA0ZjQzN2JlODNlYzBmZGMxNzFmZWM4ZDVjYTNkMTA2OTQ3IiwiYXNoYnlocS1jb20iLCJqb2JzL2pvYnMiLDE3OTcxNTA1MjNd.pDIrRNqc1sYr-...",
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
Machine-readable: [`catalog/models/ashby/jobs.json`](../../../catalog/models/ashby/jobs.json) · Store page: https://www.sandbase.ai/model/ashby/jobs
