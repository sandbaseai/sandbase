# DOI Monthly Statistics API: pricing, parameters and code examples

`doi/monthly-statistics` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Chart DOI system growth or resolution volume over time.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/monthly-statistics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/monthly-statistics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/monthly-statistics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/monthly-statistics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/doi/monthly-statistics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Inclusive upper bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$.  |
| `from` | string |  | Inclusive lower bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$.  |

## Details

This API returns monthly historical time-series data for global DOI resolutions, registered DOI totals, and prefix counts. Requests accept optional inclusive date parameters, `from` and `to`, formatted as `YYYY-MM`. When no parameters are provided, it returns all records from January 1999 to the latest available month.

### Use cases

- Plotting long-term growth and seasonal trends in global DOI resolution volumes.
- Tracking cumulative DOI and prefix registrations over custom multi-year date ranges.
- Benchmarking overall scholarly infrastructure usage for academic and industry reports.
- Forecasting server capacity needs based on historical resolution volume growth.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/monthly-statistics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | Inclusive lower bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$. |
| `to` | string | No | Inclusive upper bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "from": null,
  "month_count": 336,
  "months": [
    {
      "doi_count": null,
      "month": "1999-01",
      "prefix_count": null,
      "resolutions": 28558
    }
  ],
  "observed_at_ms": 1797150538140,
  "source_url": "https://doi.org/api/handles/10.1000/1000?type=DOI_RESOLUTIONS&type=DOI_COUNTS",
  "to": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `from` | Inclusive start month filter applied to the dataset in `YYYY-MM` format, or null if no lower bound was set. |
| `to` | Inclusive end month filter applied to the dataset in `YYYY-MM` format, or null if no upper bound was set. |
| `month_count` | Total number of monthly time-series entries returned in the `months` array. |
| `months[]` | List of monthly records detailing resolution activity and registration counts. |
| `months[].month` | The calendar month of the record formatted as `YYYY-MM`. |
| `months[].resolutions` | Total count of handle resolution requests processed during that month. |
| `months[].doi_count` | Cumulative count of registered DOIs as of that month, or null for months prior to tracking in 2003. |
| `months[].prefix_count` | Cumulative count of registered DOI prefixes as of that month, or null for months prior to tracking in 2003. |
| `observed_at_ms` | Timestamp indicating when the source data was captured, expressed in Unix epoch milliseconds. |
| `source_url` | Target URL from the handle service used to assemble resolution and count data. |

### Notes

- The `from` and `to` query parameters must strictly follow the `YYYY-MM` format matching `^[0-9]{4}-[0-9]{2}$`.
- Resolution tracking begins in `1999-01`, while `doi_count` and `prefix_count` return `null` for periods prior to 2003.
- For other resolution metrics and breakdowns, refer to [doi/resolution-statistics](/apis/doi/resolution-statistics).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/monthly-statistics.json`](../../../catalog/models/doi/monthly-statistics.json) · Store page: https://www.sandbase.ai/model/doi/monthly-statistics
