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

Raw status and date metadata for up to 200 known NCT numbers in one request (GET /api/v2/studies?filter.ids=...). Each study returns overallStatus, lastKnownStatus, whyStopped, statusVerifiedDate and the start, primary-completion, completion, first-post and last-change-post date structs with their ACTUAL or ESTIMATED type exactly as the registry states them. NCT numbers the registry does not know are listed in not_found_ids; the call fails with not_found only when none of them is known.

### When to use

You already have NCT numbers and need to know whether their start and primary completion dates are actual or estimated, or their current status.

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

### Notes

- Data comes from ClinicalTrials.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study-dates.json`](../../../catalog/models/clinicaltrials/study-dates.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study-dates
