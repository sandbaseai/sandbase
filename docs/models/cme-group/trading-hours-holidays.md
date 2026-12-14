# CME Group Trading Hours Holidays API: pricing, parameters and code examples

`cme-group/trading-hours-holidays` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To learn which dates are CME trading holidays and the asset_class_id / sub_group_id / exchange values for trading_hours_search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/trading-hours-holidays"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/trading-hours-holidays', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/trading-hours-holidays", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/trading-hours-holidays", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cme-group/trading-hours-holidays` with the body above minus `model`.

## Details

CME Globex holiday calendar from the trading-hours page: each upcoming holiday with its date and the start/end of the affected period (the window to pass to trading_hours_by_product), plus the exchange, asset-class/sub-group and Futures/Options filter vocabularies trading_hours_search accepts. Forward-looking only: CME lists upcoming holidays (about a year ahead), never past ones. Columbus Day and Veterans Day are not CME Globex holidays and do not appear.

### When to use

To learn which dates are CME trading holidays and the asset_class_id / sub_group_id / exchange values for trading_hours_search. For hours on a specific date (past or future) call trading_hours_by_product directly.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/trading-hours-holidays" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "as_of": "2026-12-13T21:21:18.913Z",
  "asset_classes": [
    {
      "id": 2,
      "name": "Agriculture",
      "sub_groups": [
        {
          "id": 1,
          "name": "Commodity Indices"
        }
      ]
    }
  ],
  "cleared_options": [
    {
      "label": "Futures",
      "value": "F"
    }
  ],
  "exchanges": [
    {
      "id": "CBOT",
      "name": "CBOT"
    }
  ],
  "holiday_count": 14,
  "holidays": [
    {
      "date": "2026-09-07",
      "end_period": "2026-09-08",
      "name": "Labor Day",
      "start_period": "2026-09-06"
    }
  ],
  "observed_at_ms": 1797196878961,
  "source_url": "https://www.cmegroup.com/trading-hours.html",
  "timezone": "America/Chicago"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/trading-hours-holidays.json`](../../../catalog/models/cme-group/trading-hours-holidays.json) · Store page: https://www.sandbase.ai/model/cme-group/trading-hours-holidays
