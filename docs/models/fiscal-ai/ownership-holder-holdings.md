# Fiscal.ai Ownership Holder Holdings API: pricing, parameters and code examples

`fiscal-ai/ownership-holder-holdings` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to read ownership from the investor's end rather than the company's - what a fund holds and how it is weighted.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ownership-holder-holdings", "holderId": "<holderId>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ownership-holder-holdings', {'holderId': '<holderId>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ownership-holder-holdings", {
  "holderId": "<holderId>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ownership-holder-holdings", sandbase.Params{
	"holderId": "<holderId>",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ownership-holder-holdings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | Calendar year of the reported quarter. Defaults to the latest reported.  |
| `quarter` | number |  | Quarter, 1 to 4.  |
| `holderId` | string | yes | Institutional holder id, from ownership/holders-list or an institutional-holders row.  |
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

This endpoint returns institutional portfolio holdings and position weights reported on Form 13F for a specific investment fund. It requires an institutional holder identifier (`holderId`), with optional parameters to filter by calendar year, quarter, and pagination bounds.

### Use cases

- Analyze the equity portfolio breakdown and asset weightings of a specific hedge fund or mutual fund.
- Track how an asset manager adjusts individual stock allocations across consecutive quarters.
- Inspect an institution's total reported positions for risk exposure analysis.
- Compare holdings across multiple fund managers using standardized 13F reporting periods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-holder-holdings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"holderId": "<holderId>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `holderId` | string | Yes | Institutional holder id, from ownership/holders-list or an institutional-holders row. |
| `year` | number | No | Calendar year of the reported quarter. Defaults to the latest reported. |
| `quarter` | number | No | Quarter, 1 to 4. |
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d63f658cd639e42c769977f51f391bb2500ea600ddf4f93f383de4866772b6de",
      "capability": "ownership/holder-holdings",
      "error": {
        "code": "invalid_option",
        "message": "Fiscal.ai rejected these options. Check the company identifiers and the event key.",
        "status": 400
      },
      "feedbackRef": "ax1R6pKfaOf",
      "feedbackToken": "v1.WyJkNjNmNjU4Y2Q2MzllNDJjNzY5OTc3ZjUxZjM5MWJiMjUwMGVhNjAwZGRmNGY5M2YzODNkZTQ4NjY3NzJiNmRlIiwiZmlzY2FsLWFpIiwib3duZXJzaGlwL2hvbGRlci1ob2xkaW5ncyIsMTc5NzE1MD...",
      "provider": "fiscal-ai",
      "providerRequestId": "8f803616-3e41-47a6-b1ba-72ab768d74c1"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique tracking identifier assigned to the request execution. |
| `alexandria[].capability` | Identifier of the data capability invoked, here ownership/holder-holdings. |
| `alexandria[].provider` | Name of the upstream data provider handling the request. |
| `alexandria[].providerRequestId` | Upstream tracking identifier assigned to the transaction. |
| `alexandria[].error.code` | Short machine-readable error code if parameter validation fails. |
| `alexandria[].error.message` | Human-readable description of why the request could not be fulfilled. |
| `alexandria[].error.status` | HTTP status code representing the outcome of the downstream query. |

### Notes

- Obtain a valid `holderId` using [fiscal-ai/ownership-holders-list](/apis/fiscal-ai/ownership-holders-list) or [fiscal-ai/ownership-institutional-holders](/apis/fiscal-ai/ownership-institutional-holders).
- Queries default to the latest available quarter unless specified with integer `year` and `quarter` (1 to 4) parameters.
- Pagination is 1-indexed via `pageNumber`, with `pageSize` supporting up to 250 records per page.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-holder-holdings.json`](../../../catalog/models/fiscal-ai/ownership-holder-holdings.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-holder-holdings
