# Fiscal.ai Fund Letters Investor API: pricing, parameters and code examples

`fiscal-ai/fund-letters-investor` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to understand how a firm invests before weighting what it says about a company.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-investor", "investorId": "<investorId>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-investor', {'investorId': '<investorId>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-investor", {
  "investorId": "<investorId>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-investor", sandbase.Params{
	"investorId": "<investorId>",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-investor` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `investorId` | string | yes | Investor id, from fund-letters/investors. Permanent.  |

## Details

This endpoint returns an investment firm's fund-letter profile based on analysis of its published letters. It requires an investor identifier string to retrieve the firm's strategic focus, commentary patterns, and investment history.

### Use cases

- Evaluate an investment firm's historical positioning and philosophy before reviewing its commentary on specific assets.
- Cross-reference an investor's stated portfolio strategy against their reported institutional holdings.
- Assess the credibility and past focus areas of fund managers authoring market commentary.
- Build analytical profiles of fund managers based on primary letter disclosures rather than external marketing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-investor" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"investorId": "<investorId>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `investorId` | string | Yes | Investor id, from fund-letters/investors. Permanent. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d714bf106a3c864aa8b3161820054d362016aed28efabf2e07bb4b78d825a882",
      "capability": "fund-letters/investor",
      "error": {
        "code": "invalid_option",
        "message": "Fiscal.ai rejected these options. Check the company identifiers and the event key.",
        "status": 400
      },
      "feedbackRef": "aFsof4PPJy4",
      "feedbackToken": "v1.WyJkNzE0YmYxMDZhM2M4NjRhYThiMzE2MTgyMDA1NGQzNjIwMTZhZWQyOGVmYWJmMmUwN2JiNGI3OGQ4MjVhODgyIiwiZmlzY2FsLWFpIiwiZnVuZC1sZXR0ZXJzL2ludmVzdG9yIiwxNzk3MTUwNTc4XQ...",
      "provider": "fiscal-ai",
      "providerRequestId": "8a1bb7cc-d8e5-4bb3-95c6-52ae51558651"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the provider response objects and request metadata. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal tracking hash for the request execution. |
| `alexandria[].capability` | The specific capability called within the service, returning 'fund-letters/investor'. |
| `alexandria[].error` | Object containing error details if the request parameters failed validation or could not be processed. |
| `alexandria[].error.code` | Error code identifier indicating the category of failure, such as 'invalid_option'. |
| `alexandria[].error.message` | Descriptive text detailing why the request was rejected by the provider. |
| `alexandria[].error.status` | HTTP status code associated with the provider error, such as 400. |
| `alexandria[].provider` | Identifier string for the upstream data source, set to 'fiscal-ai'. |
| `alexandria[].providerRequestId` | UUID assigned to the transaction by the upstream provider. |

### Notes

- The required `investorId` parameter is permanent and can be obtained via the [fiscal-ai/fund-letters-investors](/apis/fiscal-ai/fund-letters-investors) endpoint.
- Passing invalid or placeholder identifiers will result in a 400 status error with code `invalid_option`.
- You can review specific letters referenced in the profile using [fiscal-ai/fund-letters-detail](/apis/fiscal-ai/fund-letters-detail).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-investor.json`](../../../catalog/models/fiscal-ai/fund-letters-investor.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-investor
