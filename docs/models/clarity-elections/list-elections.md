# Clarity Elections List Elections API: pricing, parameters and code examples

`clarity-elections/list-elections` · data API · Clarity Elections · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find the election id of a county's or state's election (e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/list-elections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clarity-elections/list-elections', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clarity-elections/list-elections", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clarity-elections/list-elections", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clarity-elections/list-elections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over…  |
| `state` | string |  | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$.  |
| `county` | string |  | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site.  |

## Details

The Clarity Elections List Elections API retrieves a chronological list of elections published by a specific Clarity Election Night Reporting (ENR) site, ordered newest first. It returns election identifiers, names, dates, and results URLs for state-level or county-level jurisdictions. Requests require either a two-letter US state code (with an optional county name) or a full Clarity ENR URL.

### Use cases

- Look up the election ID for a specific county or state contest before calling the results endpoint.
- Determine whether a specific US county or state publishes its election data on Clarity ENR.
- Extract the exact results URL for past or newly posted elections in a target jurisdiction.
- Audit available historical election datasets across county-level election reporting sites.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clarity-elections/list-elections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `county` | string | No | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site. |
| `state` | string | No | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$. |
| `url` | string | No | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over state and county. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "de555fe3cb5ec7125a9e56ac3ba83de84378a56e58efa5bdbaa975f1f37c2f79",
      "capability": "elections/list_elections",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: state: pass state (two letters) or url",
        "status": 400
      },
      "feedbackRef": "aiWI5bhXKK6",
      "feedbackToken": "v1.WyJkZTU1NWZlM2NiNWVjNzEyNWE5ZTU2YWMzYmE4M2RlODQzNzhhNTZlNThlZmE1YmRiYWE5NzVmMWYzN2MyZjc5IiwicmVzdWx0cy1lbnItY2xhcml0eWVsZWN0aW9ucy1jb20iLCJlbGVjdGlvbnMvbG...",
      "provider": "results-enr-clarityelections-com",
      "providerRequestId": "25b95bfe-26bb-47c9-9a6c-3af0d051ceea",
      "workflowRunId": "25b95bfe-26bb-47c9-9a6c-3af0d051ceea"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list of execution records generated for the requested capability call. |
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier representing the platform execution record. |
| `alexandria[].capability` | The specific operation executed, formatted as 'elections/list_elections'. |
| `alexandria[].error.code` | A machine-readable error classification string, such as 'invalid_option'. |
| `alexandria[].error.message` | A human-readable description of why the request failed or what parameters were missing. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 400. |
| `alexandria[].provider` | The identifier of the underlying service domain, such as 'results-enr-clarityelections-com'. |
| `alexandria[].workflowRunId` | A UUID string identifying the workflow instance run. |

### Notes

- Requests require either a two-letter 'state' code (pattern ^[A-Za-z]{2}$) or a complete 'url'; if 'url' is provided, it overrides both 'state' and 'county'.
- When querying a county site, 'county' path segments are case-sensitive and must replace spaces with underscores (e.g., 'Black_Hawk').
- Once an election ID is retrieved, use [clarity-elections/get-results](/apis/clarity-elections/get-results) to fetch contest outcomes or [clarity-elections/latest](/apis/clarity-elections/latest) to inspect the most recent election directly.
- Data comes from Clarity Elections and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clarity-elections/list-elections.json`](../../../catalog/models/clarity-elections/list-elections.json) · Store page: https://www.sandbase.ai/model/clarity-elections/list-elections
