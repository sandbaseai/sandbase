# ClinicalTrials.gov Study Dates API: pricing, parameters and code examples

`clinicaltrials/study-dates` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You already have NCT numbers and need to know whether their start and primary completion dates are actual or estimated, or their current status.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/study-dates", "nct_ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/study-dates', {'nct_ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/study-dates", {
  "nct_ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/study-dates", sandbase.Params{
	"nct_ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/clinicaltrials/study-dates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `nct_ids` | array | yes | NCT numbers to resolve. Duplicates are collapsed.  |

## Details

This API returns status details and milestone dates for up to 200 ClinicalTrials.gov studies in a single request. It provides fields such as overall status, verification dates, and milestone date structures labeled as actual or estimated. The endpoint requires an array of valid NCT identifier strings.

### Use cases

- Verify whether study start and primary completion dates are confirmed actuals or estimated projections.
- Track status changes and recorded reasons for stopped trials across a batch of known NCT numbers.
- Synchronize trial milestones and status verification dates into internal clinical databases.
- Filter a monitored portfolio of studies by their current overall status without fetching full records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/study-dates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nct_ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `nct_ids` | array<string> | Yes | NCT numbers to resolve. Duplicates are collapsed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "790d06284a030af4ece6a31e14270b9c1263b48da9cdffb8fd770de3576c9491",
      "capability": "clinical-trials/study_dates",
      "error": {
        "code": "invalid_option",
        "message": "clinicaltrials-gov/study_dates: data/nct_ids/0 must match pattern \"^[Nn][Cc][Tt][0-9]{8}$\".",
        "status": 400
      },
      "feedbackRef": "aD8eXpJKbyY",
      "feedbackToken": "v1.WyI3OTBkMDYyODRhMDMwYWY0ZWNlNmEzMWUxNDI3MGI5YzEyNjNiNDhkYTljZGZmYjhmZDc3MGRlMzU3NmM5NDkxIiwiY2xpbmljYWx0cmlhbHMtZ292IiwiY2xpbmljYWwtdHJpYWxzL3N0dWR5X2RhdG...",
      "provider": "clinicaltrials-gov"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier assigned to the operation. |
| `alexandria[].capability` | The specific capability namespace executed by the request. |
| `alexandria[].provider` | The upstream data provider identifier. |
| `alexandria[].error.code` | Machine-readable error classification string. |
| `alexandria[].error.message` | Human-readable description explaining the validation failure or error condition. |
| `alexandria[].error.status` | Numeric HTTP status code associated with the error. |
| `alexandria[].feedbackRef` | Short tracking reference code for reporting execution issues. |
| `alexandria[].feedbackToken` | Base64-encoded token containing execution metadata for diagnostic support. |

### Notes

- Every input item in `nct_ids` must match the regular expression pattern `^[Nn][Cc][Tt][0-9]{8}$`, up to a limit of 200 IDs per request.
- Duplicate NCT identifiers in the request array are automatically collapsed before processing.
- If none of the requested IDs exist in the registry, the call returns an error, whereas partially matched sets place unknown IDs into `not_found_ids`.
- To retrieve comprehensive trial protocol and outcome data beyond status and dates, use [clinicaltrials/study](/apis/clinicaltrials/study).
- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study-dates.json`](../../../catalog/models/clinicaltrials/study-dates.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study-dates
