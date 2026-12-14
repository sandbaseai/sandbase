# ClinicalTrials.gov Study Dates API: pricing, parameters and code examples

`clinicaltrials/study-dates` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You already have NCT numbers and need to know whether their start and primary completion dates are actual or estimated, or their current status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/studies?filter.ids=NCT05159778,NCT03544723,NCT05681728&fields=NCTId,OverallStatus,LastKnownStatus,WhyStopped,StatusVerified...",
  "found_count": 3,
  "not_found_ids": [],
  "observed_at_ms": 1790705149522,
  "requested_count": 3,
  "studies": [
    {
      "completion_date": {
        "date": "2023-04-12",
        "type": "ACTUAL"
      },
      "last_known_status": null,
      "last_update_post_date": {
        "date": "2023-06-22",
        "type": "ACTUAL"
      },
      "nct_id": "NCT05159778",
      "overall_status": "COMPLETED",
      "primary_completion_date": {
        "date": "2023-03-22",
        "type": "ACTUAL"
      },
      "source_url": "https://clinicaltrials.gov/study/NCT05159778",
      "start_date": {
        "date": "2021-11-09",
        "type": "ACTUAL"
      },
      "status_verified_date": "2022-07",
      "study_first_post_date": {
        "date": "2021-12-16",
        "type": "ACTUAL"
      },
      "why_stopped": null
    }
  ]
}
```

### Notes

- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study-dates.json`](../../../catalog/models/clinicaltrials/study-dates.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study-dates
