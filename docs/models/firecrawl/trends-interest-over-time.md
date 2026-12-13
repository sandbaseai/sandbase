# Firecrawl Trends Interest Over Time API: pricing, parameters and code examples

`firecrawl/trends-interest-over-time` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Trend lines, seasonality, or comparing popularity of terms over a period.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-interest-over-time", "keywords": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-interest-over-time', {'keywords': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-interest-over-time", {
  "keywords": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-interest-over-time", sandbase.Params{
	"keywords": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/firecrawl/trends-interest-over-time` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$.  |
| `time` | string |  | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or…  |
| `category` | number |  | Trends category id; 0 is all categories.  |
| `keywords` | array | yes | 1 to 5 search terms or topic ids, compared on one relative 0-100 scale.  |
| `property` | string |  | Which search to measure: web, images, news, youtube or shopping.  |

## Details

This API retrieves search interest over time for 1 to 5 terms or topic IDs normalized on a relative 0 to 100 scale. It accepts search keywords alongside optional filters for geography, category, search property, and custom or preset time windows. Returned data breaks down relative trend lines into minute, hourly, daily, weekly, or monthly time buckets based on the requested duration.

### Use cases

- Track multi-year seasonality trends and cyclical demand peaks for specific product categories.
- Compare the historical search popularity of up to five competing brand names over time.
- Evaluate short-term interest spikes for breaking events using hourly or minute-level resolutions.
- Analyze historical adoption trajectories for technology terms starting from 2004 to present.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-interest-over-time" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | number | No | Trends category id; 0 is all categories. |
| `geo` | string | No | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$. |
| `keywords` | array<string> | Yes | 1 to 5 search terms or topic ids, compared on one relative 0-100 scale. |
| `property` | string | No | Which search to measure: web, images, news, youtube or shopping. |
| `time` | string | No | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or month. Pattern: ^(now 1-H/now 4-H/now 1-d/now 7-d/today 1-m/today 3-m/today 12-m/today 5-y/all/[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{4}-[0-9]{2}-[0-9]{2})$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "9e987dcfde6e4bc7cf45176d1a063d5b40260c0deec8fd29a9b520375c41706f",
      "capability": "trends/interest_over_time",
      "error": {
        "code": "provider_error",
        "message": "The data source changed what it returns, and this provider can no longer read it. Retrying will not help until the provider is updated. Nothing was charged.",
        "status": 502
      },
      "feedbackRef": "afbpY32bpk3",
      "feedbackToken": "v1.WyI5ZTk4N2RjZmRlNmU0YmM3Y2Y0NTE3NmQxYTA2M2Q1YjQwMjYwYzBkZWVjOGZkMjlhOWI1MjAzNzVjNDE3MDZmIiwiZmlyZWNyYXdsLXRyZW5kcyIsInRyZW5kcy9pbnRlcmVzdF9vdmVyX3RpbWUiLD...",
      "provider": "firecrawl-trends",
      "providerRequestId": "09c2ad3c-6510-43cd-be5b-48d4cc4c0122",
      "workflowRunId": "09c2ad3c-6510-43cd-be5b-48d4cc4c0122"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of execution result objects corresponding to the requested capability. |
| `alexandria[].alexandriaId` | Unique hex-encoded identifier for the specific execution item. |
| `alexandria[].capability` | Name of the capability executed, such as trends/interest_over_time. |
| `alexandria[].error` | Details regarding any upstream failure encountered during execution. |
| `alexandria[].error.code` | Short machine-readable error string indicating the failure category. |
| `alexandria[].error.message` | Descriptive explanation of the error returned by the execution service. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 502. |
| `alexandria[].feedbackToken` | Opaque token string used to submit feedback or report issues for this run. |
| `alexandria[].providerRequestId` | Unique UUID assigned to track the execution request with the provider. |
| `creditsCost` | Total billing credits consumed by the API request. |

### Notes

- Accepts between 1 and 5 search terms or topic IDs in the `keywords` array, returning relative values rather than absolute search volume counts.
- The `time` parameter accepts presets like `today 12-m`, `now 7-d`, `all`, or formatted date intervals `YYYY-MM-DD YYYY-MM-DD` starting as early as 2004-01-01.
- Low search volumes do not raise system errors; terms with insufficient activity return zero values marked with missing data flags.
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-interest-over-time.json`](../../../catalog/models/firecrawl/trends-interest-over-time.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-interest-over-time
