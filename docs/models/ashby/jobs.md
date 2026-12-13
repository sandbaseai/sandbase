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

Returns all active job postings published on an organization's Ashby job board, including location details, publish dates, application links, and salary compensation tiers. Requests require either the job board slug or the full Ashby board URL. Results can be filtered by keyword, department, team, workplace type, or remote status and paginated via limit and offset parameters.

### Use cases

- Enumerate all open roles for an employer using their Ashby board slug.
- Filter an organization's job openings by department, employment type, or remote eligibility.
- Retrieve published salary and compensation tier breakdowns across an employer's open roles.
- Build a job search interface that queries positions matching title keywords and geographic locations.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of execution result items or error reports returned for the request. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the specific API execution record. |
| `alexandria[].capability` | Identifier of the API endpoint or operation that handled the request, such as 'jobs/jobs'. |
| `alexandria[].error` | Error container object present when the request fails validation or processing. |
| `alexandria[].error.code` | Machine-readable string error code indicating the failure reason, such as 'missing_option'. |
| `alexandria[].error.message` | Human-readable explanation of why the API request failed validation. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, formatted as an integer. |
| `alexandria[].provider` | Identifier of the service provider target, such as 'ashbyhq-com'. |

### Notes

- Exactly one of 'board' or 'url' must be supplied; submitting neither returns a 400 'missing_option' error.
- Pagination is 1-based using the 'page' parameter, and 'per_page' accepts values up to 1000 to fetch an entire board in a single call.
- Valid values for 'employment_type' are FullTime, PartTime, Intern, Contract, and Temporary, while 'workplace_type' accepts Remote, Hybrid, or OnSite.
- Use [ashby/job](/apis/ashby/job) to retrieve the full job description, deadline, and compensation philosophy for a single posting.
- Data comes from Ashby and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/jobs.json`](../../../catalog/models/ashby/jobs.json) · Store page: https://www.sandbase.ai/model/ashby/jobs
