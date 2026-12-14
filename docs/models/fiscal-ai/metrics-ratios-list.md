# Fiscal.ai Metrics Ratios List API: pricing, parameters and code examples

`fiscal-ai/metrics-ratios-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Call to find a ratio id before requesting a series, and to check `hasDailyData` before asking for a daily one - not every ratio has it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/metrics-ratios-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/metrics-ratios-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/metrics-ratios-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/metrics-ratios-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/metrics-ratios-list` with the body above minus `model`.

## Details

This API returns a master directory of available financial metrics and ratios alongside their metadata and calculation formulas. It requires no request parameters or request body. Use it to discover valid ratio identifiers and verify whether daily historical data is supported before requesting time-series values.

### Use cases

- Discover valid ratio identifiers to use when requesting periodic metric series.
- Verify if a metric supports daily frequency before querying daily ratio endpoints.
- Populate metric selection menus and category filters in financial analysis tools.
- Retrieve formatting rules and human-readable formulas to display alongside calculated metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/metrics-ratios-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "category": "Valuation",
    "formulaHuman": "Stock Price",
    "hasDailyData": true,
    "isCurrency": true,
    "metricFormat": "ratio",
    "metricName": "Stock Price",
    "ratioId": "market_data_share_price"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].category` | The high-level classification grouping for the metric, such as Valuation. |
| `[].formulaHuman` | A plain-text description or calculation formula explaining how the metric is derived. |
| `[].hasDailyData` | A boolean indicating whether daily time-series data is available for this metric. |
| `[].isCurrency` | A boolean flag indicating whether the metric value represents a monetary currency amount. |
| `[].metricFormat` | The display format type for the metric, such as 'ratio' or 'number'. |
| `[].metricName` | The human-readable label or title of the metric. |
| `[].ratioId` | The unique machine-readable string identifier used to request this metric in series endpoints. |

### Notes

- This endpoint takes no request parameters and returns all metrics in a single JSON array without pagination.
- Verify that `hasDailyData` is true before requesting metric records from [fiscal-ai/ratios-daily](/apis/fiscal-ai/ratios-daily).
- Use the values found in `ratioId` to query historical interval metrics in [fiscal-ai/ratios-series](/apis/fiscal-ai/ratios-series).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/metrics-ratios-list.json`](../../../catalog/models/fiscal-ai/metrics-ratios-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/metrics-ratios-list
