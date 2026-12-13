# Clarity Elections Get Results API: pricing, parameters and code examples

`clarity-elections/get-results` · data API · Clarity Elections · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Election-night or canvass results for a county or state on Clarity, including down-ballot and local races (city council, school board, ballot questions) national outlets skip.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/get-results"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clarity-elections/get-results', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clarity-elections/get-results", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clarity-elections/get-results", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clarity-elections/get-results` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over…  |
| `state` | string |  | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$.  |
| `county` | string |  | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site.  |
| `contest` | string |  | Only contests whose name contains this text (case-insensitive), e.g. Senator, Mayor, School Board.  |
| `version` | string |  | Pin one published upload (the number current_ver.txt returns, echoed as election.version). Omit for the newest upload. Pattern: ^[0-9]{1,12}$.  |
| `category` | string |  | Only contests whose ballot section contains this text (case-insensitive), e.g. Federal, County, Municipal.  |
| `election_id` | string |  | Clarity election id (EID) from list_elections or from the site URL, e.g. 127562. Pattern: ^[0-9]{1,12}$.  |

## Details

Returns contest results, candidate vote totals, turnout figures, and winner or recount flags for a specified Clarity election. Requests require either a direct Clarity results page URL or a two-letter state code and numeric election ID. Optional filters allow scoping results by contest name, ballot section category, or specific upload version.

### Use cases

- Tracking vote counts and precinct reporting percentages on election night across county and statewide races.
- Monitoring local races such as school board, city council, and ballot measures not tracked by national news outlets.
- Auditing official post-election canvass figures, turnout statistics, and recount declarations.
- Polling for new results over time by checking if the returned upload version has incremented.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clarity-elections/get-results" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only contests whose ballot section contains this text (case-insensitive), e.g. Federal, County, Municipal. |
| `contest` | string | No | Only contests whose name contains this text (case-insensitive), e.g. Senator, Mayor, School Board. |
| `county` | string | No | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site. |
| `election_id` | string | No | Clarity election id (EID) from list_elections or from the site URL, e.g. 127562. Pattern: ^[0-9]{1,12}$. |
| `state` | string | No | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$. |
| `url` | string | No | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over state and county. |
| `version` | string | No | Pin one published upload (the number current_ver.txt returns, echoed as election.version). Omit for the newest upload. Pattern: ^[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ca347fd89a10432f70fd49175eea5d092ef50321496d57258eceb1db750a3a22",
      "capability": "elections/get_results",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: state: pass state (two letters) or url",
        "status": 400
      },
      "feedbackRef": "afmhrRz9Ocq",
      "feedbackToken": "v1.WyJjYTM0N2ZkODlhMTA0MzJmNzBmZDQ5MTc1ZWVhNWQwOTJlZjUwMzIxNDk2ZDU3MjU4ZWNlYjFkYjc1MGEzYTIyIiwicmVzdWx0cy1lbnItY2xhcml0eWVsZWN0aW9ucy1jb20iLCJlbGVjdGlvbnMvZ2...",
      "provider": "results-enr-clarityelections-com",
      "providerRequestId": "7d85ed16-f8db-4bb3-867c-6b1919a6c6da",
      "workflowRunId": "7d85ed16-f8db-4bb3-867c-6b1919a6c6da"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique alphanumeric string identifying the execution record. |
| `alexandria[].capability` | The specific operation executed, such as elections/get_results. |
| `alexandria[].error.code` | Machine-readable string classifying the failure when a request fails validation. |
| `alexandria[].error.message` | Human-readable explanation of why the input parameters were rejected. |
| `alexandria[].error.status` | HTTP status code representing the error, such as 400 for bad input. |
| `alexandria[].provider` | Internal system slug indicating the underlying data service target. |
| `alexandria[].workflowRunId` | Identifier tracking the backend execution instance for the request. |

### Notes

- You must provide either a complete results page URL via `url`, or a two-letter `state` code and an `election_id` discoverable via [clarity-elections/list-elections](/apis/clarity-elections/list-elections).
- For county-specific elections queried without a URL, specify `county` formatted with underscores instead of spaces to match the Clarity URL path segment.
- By default, the endpoint pulls the most recent vote batch; pass a numeric `version` to lock results to a specific historical upload snapshot.
- For drill-down data on a single race or district, use [clarity-elections/get-contest-details](/apis/clarity-elections/get-contest-details).
- Data comes from Clarity Elections and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clarity-elections/get-results.json`](../../../catalog/models/clarity-elections/get-results.json) · Store page: https://www.sandbase.ai/model/clarity-elections/get-results
