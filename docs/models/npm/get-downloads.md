# npm Get Downloads API: pricing, parameters and code examples

`npm/get-downloads` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range` for a daily series.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/get-downloads", "packages": ["express", "react"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/get-downloads', {'packages': ['express', 'react']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/get-downloads", {
  "packages": [
    "express",
    "react"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/get-downloads", sandbase.Params{
	"packages": []any{"express", "react"},
})
```

Same call via the path form: `POST /v1/api/npm/get-downloads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string |  | `last-day`, `last-week`, `last-month`, `last-year`, a single `YYYY-MM-DD` or a `YYYY-MM-DD:YYYY-MM-DD` range (npm caps ranges at 18 months). Counts lag the current day by 1-3 days. Pattern:…  |
| `packages` | array | yes | 1-128 package names.  |

## Details

The npm Get Downloads API returns point download totals for one or more packages across a specified timeframe. It accepts a list of package names alongside standard relative periods or explicit date ranges.

### Use cases

- Compare the total weekly download counts between competing open-source libraries.
- Track the monthly download volume of a specific package over time.
- Evaluate package popularity metrics before adopting a new dependency.
- Monitor total annual downloads across a suite of organizational packages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/get-downloads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"packages": ["express", "react"], "period": "last-week"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `packages` | array<string> | Yes | 1-128 package names. |
| `period` | string | No | `last-day`, `last-week`, `last-month`, `last-year`, a single `YYYY-MM-DD` or a `YYYY-MM-DD:YYYY-MM-DD` range (npm caps ranges at 18 months). Counts lag the current day by 1-3 days. Pattern: ^(last-day/last-week/last-month/last-year/[0-9]{4}-[0-9]{2}-[0-9]{2}(:[0-9]{4}-[0-9]{2}-[0-9]{2})?)$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797263144724,
  "period": "last-week",
  "results": [
    {
      "downloads": 226740757,
      "end": "2026-12-13",
      "package": "express",
      "start": "2026-12-07"
    }
  ],
  "source_urls": [
    "https://api.npmjs.org/downloads/point/last-week/express,react"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds representing when the data was retrieved. |
| `period` | The period queried for the download counts, matching the requested relative preset or date range. |
| `results[]` | List of download metrics returned for each requested package. |
| `results[].downloads` | Total integer count of package downloads recorded over the specified date window. |
| `results[].end` | The end date of the measured download window in YYYY-MM-DD format. |
| `results[].package` | The name of the npm package corresponding to the download count. |
| `results[].start` | The start date of the measured download window in YYYY-MM-DD format. |
| `source_urls[]` | List of upstream npm API endpoints queried to construct the response. |

### Notes

- Accepts between 1 and 128 package names, supporting both unscoped and scoped (`@scope/name`) formats.
- The `period` parameter accepts preset strings (`last-day`, `last-week`, `last-month`, `last-year`), a single `YYYY-MM-DD` date, or a `YYYY-MM-DD:YYYY-MM-DD` range capped at 18 months.
- Download numbers lag behind the current day by 1 to 3 days, and unrecognized packages return null download counts or a `not_found` status.
- For day-by-day download breakdowns rather than aggregated totals, use [npm/get-download-range](/apis/npm/get-download-range).
- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/get-downloads.json`](../../../catalog/models/npm/get-downloads.json) · Store page: https://www.sandbase.ai/model/npm/get-downloads
