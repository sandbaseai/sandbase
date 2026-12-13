# Clarity Elections Get Contest Details API: pricing, parameters and code examples

`clarity-elections/get-contest-details` · data API · Clarity Elections · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Where a candidate or ballot question is winning or losing inside a county or state, precinct-level margins, or which counties have not finished reporting.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/get-contest-details", "contest_id": "9"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clarity-elections/get-contest-details', {'contest_id': '9'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clarity-elections/get-contest-details", {
  "contest_id": "9"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clarity-elections/get-contest-details", sandbase.Params{
	"contest_id": "9",
})
```

Same call via the path form: `POST /v1/api/clarity-elections/get-contest-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over…  |
| `state` | string |  | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$.  |
| `county` | string |  | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site.  |
| `version` | string |  | Pin one published upload (the number current_ver.txt returns, echoed as election.version). Omit for the newest upload. Pattern: ^[0-9]{1,12}$.  |
| `contest_id` | string | yes | contest_id from get_results, e.g. 1. Pattern: ^[0-9]{1,12}$.  |
| `election_id` | string |  | Clarity election id (EID) from list_elections or from the site URL, e.g. 127562. Pattern: ^[0-9]{1,12}$.  |

## Details

This endpoint returns reporting area breakdowns and vote totals for a single election contest, providing precinct-level data for county sites and county-level breakdowns for state sites. It requires a contest ID alongside either a Clarity results page URL or a combination of state, election ID, and optional county name. You can also specify an optional version number to retrieve data from a specific published snapshot.

### Use cases

- Analyze precinct-level vote margins and candidate shares for a specific county commissioner race.
- Monitor which counties have uncompleted precinct reporting in a statewide ballot measure.
- Map vote distributions by precinct or district for legislative contests.
- Compare contest vote shifts between different published upload versions during tabulation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clarity-elections/get-contest-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contest_id": "9"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `contest_id` | string | Yes | contest_id from get_results, e.g. 1. Pattern: ^[0-9]{1,12}$. |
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
      "alexandriaId": "9f5d877838ed56353068322d44b7117eb4677e7bc29b298429c3ceb7e35d949e",
      "capability": "elections/get_contest_details",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: state: pass state (two letters) or url",
        "status": 400
      },
      "feedbackRef": "auHMz511Hz6",
      "feedbackToken": "v1.WyI5ZjVkODc3ODM4ZWQ1NjM1MzA2ODMyMmQ0NGI3MTE3ZWI0Njc3ZTdiYzI5YjI5ODQyOWMzY2ViN2UzNWQ5NDllIiwicmVzdWx0cy1lbnItY2xhcml0eWVsZWN0aW9ucy1jb20iLCJlbGVjdGlvbnMvZ2...",
      "provider": "results-enr-clarityelections-com",
      "providerRequestId": "a05a6517-37dc-4dd6-8959-ea29145ae68b",
      "workflowRunId": "a05a6517-37dc-4dd6-8959-ea29145ae68b"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the execution record. |
| `alexandria[].capability` | The specific capability name invoked for the workflow, such as elections/get_contest_details. |
| `alexandria[].error.code` | Machine-readable error category string returned when input validation fails. |
| `alexandria[].error.message` | Human-readable explanation describing why the workflow rejected the input parameters. |
| `alexandria[].error.status` | HTTP status code indicating the error outcome, such as 400 for bad parameters. |
| `alexandria[].provider` | The system domain or provider handling the underlying election data retrieval. |
| `alexandria[].workflowRunId` | UUID identifying the specific execution instance of the election workflow. |

### Notes

- You must provide either a results.enr.clarityelections.com url or a two-letter state code and election_id; county sites also require the county parameter.
- The contest_id parameter must be a numeric string matching an ID discovered through [clarity-elections/get-results](/apis/clarity-elections/get-results).
- To target a specific historical publication, pass the numeric version string; omitting version defaults to the most recent published upload.
- Data comes from Clarity Elections and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clarity-elections/get-contest-details.json`](../../../catalog/models/clarity-elections/get-contest-details.json) · Store page: https://www.sandbase.ai/model/clarity-elections/get-contest-details
