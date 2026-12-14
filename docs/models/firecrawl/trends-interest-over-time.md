# Firecrawl Trends Interest Over Time API: pricing, parameters and code examples

`firecrawl/trends-interest-over-time` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Trend lines, seasonality, or comparing popularity of terms over a period.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-interest-over-time", "keywords": ["pizza"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-interest-over-time', {'keywords': ['pizza']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-interest-over-time", {
  "keywords": [
    "pizza"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-interest-over-time", sandbase.Params{
	"keywords": []any{"pizza"},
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

Returns normalized search interest over time for 1 to 5 terms or topic IDs on a relative 0 to 100 scale. Requests require an array of keywords and accept optional parameters for time window, geographic region, category ID, and search property. Results are grouped into time buckets with resolution scaling automatically from minutes to months based on the requested date range.

### Use cases

- Plot longitudinal trend lines to analyze interest shifts for a specific term over months or years.
- Evaluate recurring seasonal patterns in demand across different times of the year.
- Directly compare the relative popularity trajectories of up to five competing search terms on a shared scale.
- Track hourly or daily spikes in interest following breaking news or product announcements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-interest-over-time" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["pizza"]}'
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
  "averages": [],
  "category": 0,
  "data_status": "ok",
  "geo": "",
  "keywords": [
    "pizza"
  ],
  "observed_at_ms": 1797239257004,
  "points": [
    {
      "extends_beyond_range": false,
      "has_data": [
        true
      ],
      "label": "Dec 14 – 20, 2025",
      "partial": false,
      "time": "2025-12-14T00:00:00Z",
      "timestamp": 1765670400,
      "values": [
        40
      ]
    }
  ],
  "property": "web",
  "resolution": "WEEK",
  "source_url": "https://trends.firecrawl.dev/explore?q=pizza&date=today+12-m",
  "time": "today 12-m",
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data_status` | Indicates whether search volume data was sufficient, returning 'ok' or 'insufficient_volume'. |
| `resolution` | The time granularity of each data bucket, such as 'WEEK', 'DAY', 'HOUR', or 'MINUTE'. |
| `points[].time` | The starting point of the interval represented as an ISO 8601 UTC timestamp string. |
| `points[].timestamp` | The start of the bucket interval represented as a Unix epoch timestamp in seconds. |
| `points[].values[]` | Relative search interest scores from 0 to 100 for each keyword, indexed against the peak point across all compared terms. |
| `points[].has_data[]` | Boolean flags indicating whether each keyword had sufficient search volume during that specific time interval. |
| `points[].partial` | Boolean flag indicating if the bucket represents an ongoing, incomplete time interval. |
| `points[].extends_beyond_range` | Boolean flag indicating whether the bucket aligns to standard calendar boundaries that fall partially outside the requested date range. |

### Notes

- Values represent relative search interest on a 0 to 100 scale rather than absolute search volume counts; a zero value paired with `has_data: false` signals volume too low to measure rather than zero demand.
- The `time` parameter accepts preset periods (e.g., `now 1-H`, `today 12-m`, `today 5-y`) or a custom date span formatted as `YYYY-MM-DD YYYY-MM-DD` starting from 2004-01-01.
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-interest-over-time.json`](../../../catalog/models/firecrawl/trends-interest-over-time.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-interest-over-time
